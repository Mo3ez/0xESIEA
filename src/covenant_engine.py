"""
Layer 2 (On-Chain): Kaspa L1 Toccata SilverScript Covenant Engine.

Compiles `contracts/kasvault_lane.sil` using Rusty Kaspa v2.1.0 (`kaspa.experimental.silverscript`),
builds genuine TX_VERSION = 1 transactions with explicit `compute_budget` and Schnorr `SIGHASH_ALL`
signatures, computes KIP-9 storage mass, and verifies scripts through the real Rust SilverScript
VM (`debug_call`) before/alongside live wRPC submission.
"""

from __future__ import annotations

import pathlib
from dataclasses import dataclass
from typing import Any, Literal

import kaspa
import kaspa.experimental.silverscript as silverscript

SOMPI_PER_KAS = 100_000_000
TX_VERSION_COVENANT = 1
DEFAULT_COMPUTE_BUDGET = 150
DEFAULT_SUBNETWORK_ID = "00" * 20

CONTRACT_PATH = pathlib.Path(__file__).resolve().parent.parent / "contracts" / "kasvault_lane.sil"


@dataclass(frozen=True)
class LanePolicy:
    lane_id: str
    label: str
    agent_id: str
    max_spend_sompi: int = 500_000_000    # 5.0 KAS
    min_spend_sompi: int = 50_000_000     # 0.5 KAS (KIP-9 safe)
    min_change_sompi: int = 100_000_000   # 1.0 KAS (KIP-9 safe)
    max_fee_sompi: int = 500_000          # 0.005 KAS (anti fee-burn)
    min_daa_age: int = 600                # ~60s at 10 BPS (anti-smurfing)


@dataclass
class CompiledLane:
    policy: LanePolicy
    source: str
    constructor_args: list[Any]
    compiled: silverscript.CompiledContract
    p2sh_spk: kaspa.ScriptPublicKey
    address: str
    cold_spk_with_version: bytes
    agent_pubkey_hex: str
    owner_pubkey_hex: str


def encode_spk_with_version(spk: kaspa.ScriptPublicKey) -> bytes:
    """
    Kaspa OpTxOutputSpk encodes ScriptPublicKey as:
    2-byte big-endian uint16 version (0x0000 for v0) + raw script bytes.
    """
    version_bytes = int(spk.version).to_bytes(2, "big")
    return version_bytes + bytes.fromhex(spk.script)


def build_p2sh_unlocking_script(
    compiled: silverscript.CompiledContract,
    entrypoint: str,
    args: list[Any],
) -> bytes:
    """Concatenate SilverScript entrypoint call bytes with pushed redeem script bytes."""
    call_bytes = compiled.build_sig_script(entrypoint, args)
    redeem_pushed = bytes.fromhex(
        kaspa.ScriptBuilder().add_data(compiled.bytecode).to_string()
    )
    return call_bytes + redeem_pushed


def compile_lane(
    policy: LanePolicy,
    agent_xonly_pubkey_hex: str,
    owner_xonly_pubkey_hex: str,
    cold_address: str,
    network_prefix: str = "testnet",
    contract_path: pathlib.Path = CONTRACT_PATH,
) -> CompiledLane:
    source = contract_path.read_text(encoding="utf-8")
    cold_spk = kaspa.pay_to_address_script(kaspa.Address(cold_address))
    cold_spk_encoded = encode_spk_with_version(cold_spk)

    ctor_args: list[Any] = [
        bytes.fromhex(agent_xonly_pubkey_hex),
        bytes.fromhex(owner_xonly_pubkey_hex),
        cold_spk_encoded,
        policy.max_spend_sompi,
        policy.min_spend_sompi,
        policy.min_change_sompi,
        policy.max_fee_sompi,
        policy.min_daa_age,
    ]
    compiled = silverscript.compile(source, ctor_args, record_debug_infos=True)
    p2sh_spk = kaspa.pay_to_script_hash_script(compiled.bytecode)
    lane_addr = kaspa.address_from_script_public_key(p2sh_spk, network_prefix).to_string()

    return CompiledLane(
        policy=policy,
        source=source,
        constructor_args=ctor_args,
        compiled=compiled,
        p2sh_spk=p2sh_spk,
        address=lane_addr,
        cold_spk_with_version=cold_spk_encoded,
        agent_pubkey_hex=agent_xonly_pubkey_hex,
        owner_pubkey_hex=owner_xonly_pubkey_hex,
    )


def sign_covenant_input(
    tx: kaspa.Transaction,
    input_index: int,
    private_key_hex: str,
) -> bytes:
    """
    Compute Kaspa Schnorr SIGHASH_ALL digest for `input_index` and return the
    exact 65-byte signature (64-byte Schnorr sig + 1-byte sighash flag 0x01)
    expected by SilverScript `sig` parameters.
    """
    sighash = kaspa.compute_sighash(tx, input_index, kaspa.SighashType.All)
    sig_with_push = bytes.fromhex(
        kaspa.sign_script_hash(sighash.to_hex(), kaspa.PrivateKey(private_key_hex))
    )
    # sign_script_hash prepends OpData65 (0x41) -> strip to raw 65 bytes for SilverScript ABI
    if len(sig_with_push) == 66 and sig_with_push[0] == 0x41:
        return sig_with_push[1:]
    return sig_with_push


def _make_utxo_ref(
    lane: CompiledLane,
    txid: str,
    index: int,
    amount_sompi: int,
    block_daa_score: int = 0,
) -> kaspa.UtxoEntryReference:
    return kaspa.UtxoEntryReference.from_dict(
        {
            "address": lane.address,
            "outpoint": {"transactionId": txid, "index": index},
            "amount": amount_sompi,
            "scriptPublicKey": {"version": int(lane.p2sh_spk.version), "script": lane.p2sh_spk.script},
            "blockDaaScore": block_daa_score,
            "isCoinbase": False,
            "covenantId": None,
        }
    )


def build_signed_covenant_tx(
    lane: CompiledLane,
    entrypoint: Literal["spend", "spendFinal", "clawback"],
    utxo_txid: str,
    utxo_index: int,
    utxo_amount_sompi: int,
    outputs: list[tuple[int, kaspa.ScriptPublicKey]],
    signer_private_key_hex: str,
    sequence: int,
    block_daa_score: int = 0,
    compute_budget: int = DEFAULT_COMPUTE_BUDGET,
    extra_utxos: list[tuple[str, int, int, int]] | None = None,
    network_id: str = "testnet-10",
) -> dict[str, Any]:
    """
    Construct a genuine TX_VERSION = 1 Kaspa covenant transaction, compute KIP-9 storage mass
    and total mass, sign input 0 (and any extra inputs for multi-lane clawback), and run
    local Rusty-Kaspa SilverScript engine verification (`debug_call`).
    """
    all_utxos = [(utxo_txid, utxo_index, utxo_amount_sompi, block_daa_score)]
    if extra_utxos:
        all_utxos.extend(extra_utxos)

    tx_inputs: list[kaspa.TransactionInput] = []
    for tid, idx, amt, daa in all_utxos:
        uref = _make_utxo_ref(lane, tid, idx, amt, daa)
        tx_inputs.append(
            kaspa.TransactionInput(
                kaspa.TransactionOutpoint(kaspa.Hash(tid), idx),
                b"",
                sequence,
                1,
                compute_budget,
                uref,
            )
        )

    tx_outputs = [kaspa.TransactionOutput(val, spk) for val, spk in outputs]

    tx = kaspa.Transaction(
        TX_VERSION_COVENANT,
        tx_inputs,
        tx_outputs,
        0,
        DEFAULT_SUBNETWORK_ID,
        0,
        b"",
        0,
    )

    sigs: list[bytes] = []
    for i in range(len(tx_inputs)):
        sig_bytes = sign_covenant_input(tx, i, signer_private_key_hex)
        sigs.append(sig_bytes)
        unlocking = build_p2sh_unlocking_script(lane.compiled, entrypoint, [sig_bytes])
        tx.inputs[i].signature_script = unlocking

    # Compute KIP-9 storage mass & transaction mass using official Rusty Kaspa SDK
    input_vals = [u[2] for u in all_utxos]
    output_vals = [v for v, _ in outputs]
    storage_mass = kaspa.calculate_storage_mass(network_id, input_vals, output_vals)
    try:
        tx_mass = kaspa.calculate_transaction_mass(network_id, tx, minimum_signatures=1)
        kaspa.update_transaction_mass(network_id, tx, minimum_signatures=1)
    except Exception:
        tx_mass = None

    # Execute through the real Rusty-Kaspa SilverScript VM (debug_call) for source-level verification
    debug_inputs = [
        {
            "utxo_value": amt,
            "prev_txid": tid,
            "prev_index": idx,
            "sequence": sequence,
        }
        for tid, idx, amt, _ in all_utxos
    ]
    debug_outputs = [
        {"value": val, "script": bytes.fromhex(spk.script)}
        for val, spk in outputs
    ]
    debug_res = silverscript.debug_call(
        lane.source,
        function_name=entrypoint,
        args=[sigs[0]],
        constructor_args=lane.constructor_args,
        tx={
            "version": TX_VERSION_COVENANT,
            "inputs": debug_inputs,
            "outputs": debug_outputs,
        },
        trace=True,
    )

    failure_report = debug_res.failure.render() if debug_res.failure else None
    failing_line = (
        debug_res.failure.frames[0].line
        if debug_res.failure and debug_res.failure.frames
        else None
    )

    return {
        "tx": tx,
        "tx_id": tx.id,
        "tx_version": TX_VERSION_COVENANT,
        "compute_budget": compute_budget,
        "sequence": sequence,
        "entrypoint": entrypoint,
        "storage_mass_kip9": storage_mass,
        "tx_mass": tx_mass,
        "fee_sompi": sum(input_vals) - sum(output_vals),
        "vm_verified": debug_res.success,
        "vm_error": debug_res.error,
        "vm_failing_line": failing_line,
        "vm_failure_report": failure_report,
        "vm_trace_steps": len(debug_res.trace) if debug_res.trace else 0,
    }

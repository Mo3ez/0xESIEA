"""
Kaspa Testnet wRPC Client & Parallel UTXO Lane Orchestrator.

Connects to live Kaspa 10 BPS Testnet (testnet-10 / testnet-12) via official
Rusty Kaspa v2.1.0 Python SDK (`kaspa.RpcClient` + `kaspa.Resolver` or direct wRPC URL).
Features:
- Real-time BlockDAG info (networkName, virtualDaaScore, blockCount, 10 BPS clock)
- Honest mode separation: node connection state vs LIVE_ON_CHAIN / SIMULATION_LOCAL_VM
- Real elapsed-time DAA clock in local VM (seconds elapsed * 10 = DAA age) with
  node-accurate relative DAA sequence lock enforcement and operator fast-forward
- Company profiles (`data/companies.json`) and EN/FR story templates (`data/demo_story.json`)
- Real live testnet-10 send & UTXO arrival tracking (`execute_live_send`, `track_live_tx`)
- Structured 7-step `steps` process trace with `reason_code` + `reason_params`
- ZERO private keys ever exposed in API responses or logs; ZERO Explorer links in simulation
"""

from __future__ import annotations

import asyncio
import json
import os
import pathlib
import time
from dataclasses import asdict, dataclass
from typing import Any, Callable, Literal

import kaspa

from .audit_layer import AuditDecision, HybridAuditEngine, PaymentRequest, VendorProfile
from .company_store import (
    COMPANIES_FILE,
    CompanyStore,
    load_story,
    validate_payment_amount,
    validate_testnet_address,
)
from .covenant_engine import (
    DEFAULT_COMPUTE_BUDGET,
    SOMPI_PER_KAS,
    CompiledLane,
    LanePolicy,
    build_signed_covenant_tx,
    compile_lane,
)

DATA_DIR = pathlib.Path(__file__).resolve().parent.parent / "data"
STATE_FILE = DATA_DIR / "demo_state.json"

DEFAULT_EXPLORER_BASE = {
    "testnet-10": "https://explorer-tn10.kaspa.org/txs/",
    "testnet-12": "https://explorer-tn12.kaspa.org/txs/",
    "mainnet": "https://explorer.kaspa.org/txs/",
}

DEFAULT_FAUCET_URL = {
    "testnet-10": "https://faucet-tn10.kaspanet.io/",
    "testnet-12": "https://faucet-tn12.kaspanet.io/",
}


@dataclass
class KeyRecord:
    private_key: str
    xonly_public_key: str
    address: str


def _new_key_record(network_prefix: str = "testnet") -> KeyRecord:
    kp = kaspa.Keypair.random()
    return KeyRecord(
        private_key=kp.private_key,
        xonly_public_key=kp.xonly_public_key,
        address=kp.to_address(network_prefix).to_string(),
    )


class KasVaultOrchestrator:
    """
    Coordinates the 3 parallel SilverScript UTXO lanes, the isolated AI Guard
    (off-chain), active company profiles, and live Kaspa Testnet wRPC connectivity.
    """

    def __init__(
        self,
        network_id: str | None = None,
        wrpc_url: str | None = None,
        state_path: pathlib.Path = STATE_FILE,
        companies_path: pathlib.Path | None = None,
        clock: Callable[[], float] | None = None,
    ) -> None:
        self.network_id = network_id or os.getenv("KASPA_NETWORK_ID", "testnet-10")
        self.wrpc_url = (wrpc_url if wrpc_url is not None else os.getenv("KASPA_WRPC_URL", "")).strip()
        self.network_prefix = "mainnet" if self.network_id == "mainnet" else "testnet"
        self.state_path = state_path
        self.companies_path = companies_path or (
            COMPANIES_FILE if state_path == STATE_FILE else state_path.parent / "companies.json"
        )
        self._clock: Callable[[], float] = clock or time.monotonic
        self._sim_time_offset_sec: float = 0.0

        self.keys: dict[str, KeyRecord] = {}
        self.demo_receivers: list[KeyRecord] = []
        self.lanes: dict[str, CompiledLane] = {}
        self.audit_engine = HybridAuditEngine()

        self.rpc_client: kaspa.RpcClient | None = None
        self.connected: bool = False
        self.connection_detail: str = "Not connected yet"
        self.dag_info: dict[str, Any] = {}

        self.local_utxos: dict[str, dict[str, Any]] = {}
        self.live_spent_sompi: dict[str, int] = {}
        self.event_log: list[dict[str, Any]] = []
        self.live_send_history: list[dict[str, Any]] = []
        self.last_failed_silverscript_line: int | None = None

        self._load_or_init_state()
        self.company_store = CompanyStore(
            vendor_addresses={
                "lane-compute": self.keys["vendor_gpu"].address,
                "lane-data": self.keys["vendor_oracle"].address,
                "lane-api": self.keys["vendor_api"].address,
            },
            path=self.companies_path,
        )
        self._compile_all_lanes()
        self.sync_vendors_from_company()

    def _now(self) -> float:
        return self._clock() + self._sim_time_offset_sec

    def _local_age_daa(self, lane_id: str) -> int:
        loc = self.local_utxos[lane_id]
        elapsed = max(0.0, self._now() - float(loc["created_at"]))
        return int(elapsed * 10)

    def fast_forward(self, seconds: float = 60.0) -> float:
        """Advance local simulation clock by `seconds` (simulation only; zero effect on live testnet)."""
        self._sim_time_offset_sec += max(0.0, float(seconds))
        return self._sim_time_offset_sec

    def _load_or_init_state(self) -> None:
        self.state_path.parent.mkdir(parents=True, exist_ok=True)
        if self.state_path.exists():
            raw = json.loads(self.state_path.read_text(encoding="utf-8"))
            self.keys = {k: KeyRecord(**v) for k, v in raw["keys"].items()}
            self.demo_receivers = [KeyRecord(**v) for v in raw.get("demo_receivers", [])]
        else:
            self.keys = {
                "funding": _new_key_record(self.network_prefix),
                "owner_cold": _new_key_record(self.network_prefix),
                "agent_compute": _new_key_record(self.network_prefix),
                "agent_data": _new_key_record(self.network_prefix),
                "agent_api": _new_key_record(self.network_prefix),
                "vendor_gpu": _new_key_record(self.network_prefix),
                "vendor_oracle": _new_key_record(self.network_prefix),
                "vendor_api": _new_key_record(self.network_prefix),
                "attacker": _new_key_record(self.network_prefix),
            }
            self._save_state()

    def _save_state(self) -> None:
        self.state_path.write_text(
            json.dumps(
                {
                    "network_id": self.network_id,
                    "keys": {k: asdict(v) for k, v in self.keys.items()},
                    "demo_receivers": [asdict(v) for v in self.demo_receivers],
                },
                indent=2,
            ),
            encoding="utf-8",
        )

    def create_demo_receiver(self) -> str:
        """Generate a server-side receiver keypair and return ONLY its public kaspatest address."""
        rec = _new_key_record(self.network_prefix)
        self.demo_receivers.append(rec)
        self._save_state()
        return rec.address

    def sync_vendors_from_company(self) -> None:
        """Rebuild AI Guard allowlist strictly from the active company profile."""
        company = self.company_store.get_active()
        self.audit_engine.whitelist.clear()
        for lane_id, b in company.budgets.items():
            base_profile = VendorProfile(
                name=b.vendor_name,
                address=b.vendor_address,
                category=b.name,
                typical_min_kas=b.usual_min_kas,
                typical_max_kas=b.usual_max_kas,
                history_kas=[b.scenario1_amount_kas],
            )
            self.audit_engine.register_vendor(base_profile)
            for extra_addr in b.extra_approved_addresses:
                self.audit_engine.register_vendor(
                    VendorProfile(
                        name=b.vendor_name,
                        address=extra_addr,
                        category=b.name,
                        typical_min_kas=b.usual_min_kas,
                        typical_max_kas=b.usual_max_kas,
                        history_kas=[b.scenario1_amount_kas],
                    )
                )

    def _budget_display_name(self, lane_id: str) -> str:
        company = self.company_store.get_active()
        if lane_id in company.budgets:
            return company.budgets[lane_id].name
        return lane_id

    def _default_policies(self) -> list[LanePolicy]:
        max_spend = int(float(os.getenv("KASVAULT_MAX_SPEND_KAS", "5.0")) * SOMPI_PER_KAS)
        min_spend = int(float(os.getenv("KASVAULT_MIN_SPEND_KAS", "0.5")) * SOMPI_PER_KAS)
        min_change = int(float(os.getenv("KASVAULT_MIN_CHANGE_KAS", "1.0")) * SOMPI_PER_KAS)
        max_fee = int(os.getenv("KASVAULT_MAX_FEE_SOMPI", "500000"))
        min_daa = int(os.getenv("KASVAULT_MIN_DAA_AGE", "600"))
        return [
            LanePolicy(
                lane_id="lane-compute",
                label="Lane-Compute (GPU Inference)",
                agent_id="agent_compute",
                max_spend_sompi=max_spend,
                min_spend_sompi=min_spend,
                min_change_sompi=min_change,
                max_fee_sompi=max_fee,
                min_daa_age=min_daa,
            ),
            LanePolicy(
                lane_id="lane-data",
                label="Lane-Data (Real-Time Oracles)",
                agent_id="agent_data",
                max_spend_sompi=max_spend,
                min_spend_sompi=min_spend,
                min_change_sompi=min_change,
                max_fee_sompi=max_fee,
                min_daa_age=min_daa,
            ),
            LanePolicy(
                lane_id="lane-api",
                label="Lane-API (Tooling & Search)",
                agent_id="agent_api",
                max_spend_sompi=max_spend,
                min_spend_sompi=min_spend,
                min_change_sompi=min_change,
                max_fee_sompi=max_fee,
                min_daa_age=min_daa,
            ),
        ]

    def _compile_all_lanes(self) -> None:
        owner = self.keys["owner_cold"]
        self._sim_time_offset_sec = 0.0
        now = self._now()
        for i, policy in enumerate(self._default_policies(), start=1):
            agent = self.keys[policy.agent_id]
            compiled_lane = compile_lane(
                policy=policy,
                agent_xonly_pubkey_hex=agent.xonly_public_key,
                owner_xonly_pubkey_hex=owner.xonly_public_key,
                cold_address=owner.address,
                network_prefix=self.network_prefix,
            )
            self.lanes[policy.lane_id] = compiled_lane
            self.live_spent_sompi.setdefault(policy.lane_id, 0)
            self.local_utxos[policy.lane_id] = {
                "txid": f"{i:02x}" * 32,
                "index": 0,
                "amount": 2_000_000_000,  # 20 KAS
                "block_daa_score": 1000,
                "created_at": now - 120.0,  # 1200 DAA old -> Ready!
                "total_spent_sompi": 0,
                "recovered": False,
            }

    def explorer_tx_url(self, txid: str) -> str:
        base = DEFAULT_EXPLORER_BASE.get(self.network_id, DEFAULT_EXPLORER_BASE["testnet-10"])
        return f"{base}{txid}"

    async def connect(self, timeout_sec: float = 15.0) -> dict[str, Any]:
        """Connect to live Kaspa Testnet via wRPC (explicit URL, Resolver, or public fallback)."""
        candidates: list[tuple[str, dict[str, Any]]] = []
        if self.wrpc_url:
            candidates.append((self.wrpc_url, {"url": self.wrpc_url, "network_id": self.network_id}))
        else:
            candidates.append(("Kaspa Resolver", {"resolver": kaspa.Resolver(), "network_id": self.network_id}))
            if self.network_id == "testnet-10":
                candidates.append(("wss://testnet10-wrpc.kasia.fyi", {"url": "wss://testnet10-wrpc.kasia.fyi", "network_id": "testnet-10"}))

        last_err = "unknown"
        for label, kwargs in candidates:
            try:
                client = kaspa.RpcClient(**kwargs)
                await asyncio.wait_for(client.connect(), timeout=timeout_sec)
                info = await asyncio.wait_for(client.get_block_dag_info(), timeout=8.0)
                self.rpc_client = client
                self.dag_info = info
                self.connected = True
                self.connection_detail = (
                    f"Connected via {label} to {info.get('networkName', self.network_id)} "
                    f"(virtualDaaScore={info.get('virtualDaaScore')})"
                )
                return {
                    "connected": self.connected,
                    "network_id": self.network_id,
                    "detail": self.connection_detail,
                    "dag_info": self.dag_info,
                }
            except Exception as exc:
                last_err = f"{label}: {type(exc).__name__}: {exc}"

        self.connected = False
        self.connection_detail = f"Offline / Local Kaspa VM ({last_err})"
        return {
            "connected": self.connected,
            "network_id": self.network_id,
            "detail": self.connection_detail,
            "dag_info": self.dag_info,
        }

    async def refresh_dag_info(self) -> dict[str, Any]:
        if not self.connected or not self.rpc_client:
            return self.dag_info
        try:
            self.dag_info = await asyncio.wait_for(self.rpc_client.get_block_dag_info(), timeout=5.0)
        except Exception:
            pass
        return self.dag_info

    async def get_address_utxos(self, address: str) -> list[dict[str, Any]]:
        if not self.connected or not self.rpc_client:
            return []
        try:
            res = await asyncio.wait_for(
                self.rpc_client.get_utxos_by_addresses({"addresses": [address]}),
                timeout=6.0,
            )
            entries = res.get("entries", []) if isinstance(res, dict) else []
            return entries
        except Exception:
            return []

    async def get_status(self) -> dict[str, Any]:
        await self.refresh_dag_info()
        current_daa = int(self.dag_info.get("virtualDaaScore", 0)) if self.dag_info else 0
        company = self.company_store.get_active()

        funding_utxos = await self.get_address_utxos(self.keys["funding"].address)
        funding_balance = sum(int(e["utxoEntry"]["amount"]) for e in funding_utxos)

        cold_utxos = await self.get_address_utxos(self.keys["owner_cold"].address)
        cold_balance = sum(int(e["utxoEntry"]["amount"]) for e in cold_utxos)

        lanes_status: list[dict[str, Any]] = []
        for lane_id, lane in self.lanes.items():
            b_cfg = company.budgets[lane_id]
            live_utxos = await self.get_address_utxos(lane.address)
            live_balance = sum(int(e["utxoEntry"]["amount"]) for e in live_utxos)
            if live_utxos:
                best = max(live_utxos, key=lambda e: int(e["utxoEntry"]["amount"]))
                utxo_daa = int(best["utxoEntry"]["blockDaaScore"])
                age_daa = max(0, current_daa - utxo_daa) if current_daa else 0
                mode = "LIVE_TESTNET"
                balance_sompi = live_balance
                utxo_count = len(live_utxos)
                total_spent = self.live_spent_sompi.get(lane_id, 0)
                recovered = False
            else:
                loc = self.local_utxos[lane_id]
                age_daa = self._local_age_daa(lane_id)
                mode = "LOCAL_RUSTY_VM"
                balance_sompi = int(loc["amount"])
                utxo_count = 1 if balance_sompi > 0 else 0
                total_spent = int(loc.get("total_spent_sompi", 0))
                recovered = bool(loc.get("recovered", False))

            remaining_daa = max(0, lane.policy.min_daa_age - age_daa)
            seconds_remaining = int((remaining_daa + 9) // 10) if remaining_daa > 0 else 0
            ready = (not recovered) and (balance_sompi >= lane.policy.min_spend_sompi) and (age_daa >= lane.policy.min_daa_age)

            if recovered:
                status_kind = "recovered"
            elif balance_sompi < lane.policy.min_spend_sompi:
                status_kind = "empty"
            elif remaining_daa > 0:
                status_kind = "locked"
            else:
                status_kind = "ready"

            lanes_status.append(
                {
                    "lane_id": lane_id,
                    "label": lane.policy.label,
                    "display_name": b_cfg.name,
                    "vendor_name": b_cfg.vendor_name,
                    "vendor_address": b_cfg.vendor_address,
                    "usual_min_kas": b_cfg.usual_min_kas,
                    "usual_max_kas": b_cfg.usual_max_kas,
                    "scenario1_amount_kas": b_cfg.scenario1_amount_kas,
                    "address": lane.address,
                    "script_pubkey_hex": lane.p2sh_spk.script,
                    "mode": mode,
                    "balance_sompi": balance_sompi,
                    "balance_kas": round(balance_sompi / SOMPI_PER_KAS, 4),
                    "total_spent_kas": round(total_spent / SOMPI_PER_KAS, 4),
                    "recovered": recovered,
                    "utxo_count": utxo_count,
                    "age_daa": age_daa,
                    "min_daa_age": lane.policy.min_daa_age,
                    "seconds_remaining": seconds_remaining,
                    "status_kind": status_kind,
                    "ready_to_spend": ready,
                    "max_spend_kas": lane.policy.max_spend_sompi / SOMPI_PER_KAS,
                    "min_spend_kas": lane.policy.min_spend_sompi / SOMPI_PER_KAS,
                    "max_fee_sompi": lane.policy.max_fee_sompi,
                    "bytecode_bytes": len(lane.compiled.bytecode),
                    "template_hash": lane.compiled.template_hash.hex()[:16] + "...",
                    "entrypoints": [e.name for e in lane.compiled.abi],
                }
            )

        all_lanes_live = bool(lanes_status) and self.connected and all(
            l["mode"] == "LIVE_TESTNET" for l in lanes_status
        )
        demo_mode = "LIVE_ON_CHAIN" if all_lanes_live else "SIMULATION_LOCAL_VM"

        return {
            "network_id": self.network_id,
            "connected": self.connected,
            "demo_mode": demo_mode,
            "all_lanes_live": all_lanes_live,
            "sim_offset_seconds": round(self._sim_time_offset_sec, 1),
            "connection_detail": self.connection_detail,
            "virtual_daa_score": current_daa,
            "block_count": self.dag_info.get("blockCount", 0),
            "faucet_url": DEFAULT_FAUCET_URL.get(self.network_id, DEFAULT_FAUCET_URL["testnet-10"]),
            "active_company_id": company.id,
            "active_company": company.model_dump(),
            "funding_wallet": {
                "address": self.keys["funding"].address,
                "balance_kas": round(funding_balance / SOMPI_PER_KAS, 4),
                "utxo_count": len(funding_utxos),
            },
            "cold_wallet": {
                "address": self.keys["owner_cold"].address,
                "balance_kas": round(cold_balance / SOMPI_PER_KAS, 4),
            },
            "vendors": {
                "gpu": company.budgets["lane-compute"].vendor_address,
                "oracle": company.budgets["lane-data"].vendor_address,
                "api": company.budgets["lane-api"].vendor_address,
            },
            "attacker_address": self.keys["attacker"].address,
            "lanes": lanes_status,
            "contract_source": next(iter(self.lanes.values())).source,
            "last_failed_silverscript_line": self.last_failed_silverscript_line,
            "recent_events": self.event_log[-20:],
            "live_history": self.live_send_history[-20:],
        }

    async def spawn_parallel_lanes_on_testnet(self, per_lane_kas: float = 15.0) -> dict[str, Any]:
        """Split funding wallet UTXOs into 3 parallel SilverScript covenant budgets on testnet-10."""
        if not self.connected or not self.rpc_client:
            return {"ok": False, "error": "Not connected to live Kaspa testnet wRPC."}

        funding_addr = self.keys["funding"].address
        entries = await self.get_address_utxos(funding_addr)
        if not entries:
            return {
                "ok": False,
                "error": (
                    f"No UTXOs found on funding wallet {funding_addr}. "
                    f"Get free testnet KAS from {DEFAULT_FAUCET_URL.get(self.network_id)} first."
                ),
            }

        per_lane_sompi = int(per_lane_kas * SOMPI_PER_KAS)
        fee_sompi = 50_000
        needed = per_lane_sompi * len(self.lanes) + fee_sompi

        total_in = sum(int(e["utxoEntry"]["amount"]) for e in entries)
        if total_in < needed:
            return {
                "ok": False,
                "error": f"Insufficient funding balance: have {total_in / SOMPI_PER_KAS:.2f} KAS, need {needed / SOMPI_PER_KAS:.2f} KAS.",
            }

        inputs: list[kaspa.TransactionInput] = []
        for e in entries:
            outp = e["outpoint"]
            ue = e["utxoEntry"]
            spk_dict = ue["scriptPublicKey"]
            spk_obj = {"version": 0, "script": spk_dict} if isinstance(spk_dict, str) else spk_dict
            uref = kaspa.UtxoEntryReference.from_dict(
                {
                    "address": funding_addr,
                    "outpoint": {"transactionId": outp["transactionId"], "index": int(outp["index"])},
                    "amount": int(ue["amount"]),
                    "scriptPublicKey": spk_obj,
                    "blockDaaScore": int(ue["blockDaaScore"]),
                    "isCoinbase": bool(ue.get("isCoinbase", False)),
                    "covenantId": None,
                }
            )
            inputs.append(
                kaspa.TransactionInput(
                    kaspa.TransactionOutpoint(kaspa.Hash(outp["transactionId"]), int(outp["index"])),
                    b"",
                    0,
                    1,
                    0,
                    uref,
                )
            )

        outputs = [
            kaspa.TransactionOutput(per_lane_sompi, lane.p2sh_spk)
            for lane in self.lanes.values()
        ]
        change = total_in - (per_lane_sompi * len(self.lanes)) - fee_sompi
        if change >= 100_000_000:
            outputs.append(
                kaspa.TransactionOutput(
                    change,
                    kaspa.pay_to_address_script(kaspa.Address(funding_addr)),
                )
            )

        tx = kaspa.Transaction(0, inputs, outputs, 0, "00" * 20, 0, b"", 0)
        signed = kaspa.sign_transaction(tx, [kaspa.PrivateKey(self.keys["funding"].private_key)], True)
        try:
            rpc_res = await self.rpc_client.submit_transaction({"transaction": signed, "allowOrphan": False})
            txid = rpc_res.get("transactionId", signed.id) if isinstance(rpc_res, dict) else signed.id
            self._record_event(
                "SPAWN_LANES",
                f"Funded 3 parallel covenant budgets ({per_lane_kas} KAS each)",
                readable=f"Deployed 3 covenant budgets ({per_lane_kas} KAS each) · {self.network_id}",
                txid=txid,
                is_live=True,
            )
            return {
                "ok": True,
                "txid": txid,
                "explorer_url": self.explorer_tx_url(txid),
                "lanes_funded": [lane.address for lane in self.lanes.values()],
            }
        except Exception as exc:
            return {"ok": False, "error": str(exc)}

    async def execute_audited_spend(
        self,
        req: PaymentRequest,
        fee_sompi: int = 200_000,
        invoice_id: str | None = None,
        is_scenario2: bool = False,
    ) -> dict[str, Any]:
        """Full Defense-in-Depth pipeline: AI Guard (off-chain) -> Kaspa Covenant (on-chain)."""
        lane = self.lanes[req.lane_id]
        company = self.company_store.get_active()
        b_cfg = company.budgets[req.lane_id]
        lane_name = b_cfg.name
        decision: AuditDecision = await self.audit_engine.evaluate(req)
        audit_dict = decision.model_dump()

        req_data = {
            "actor": company.agent_name,
            "company": company.name,
            "owner": company.owner_name,
            "lane_id": req.lane_id,
            "lane_name": lane_name,
            "vendor": req.vendor_name,
            "recipient_address": req.recipient_address,
            "amount_kas": req.amount_kas,
            "usual_min_kas": b_cfg.usual_min_kas,
            "usual_max_kas": b_cfg.usual_max_kas,
            "invoice_id": invoice_id or "",
            "reason": req.declared_task,
            "metadata": req.untrusted_metadata,
        }

        if decision.verdict != "APPROVE":
            steps = self._build_process_steps(
                scenario="injection_or_blocked",
                lane=lane,
                request_data=req_data,
                audit=audit_dict,
                onchain=None,
            )
            self._record_event(
                "LAYER1_BLOCK",
                f"[{req.lane_id}] Blocked {req.amount_kas} KAS to {req.vendor_name} ({decision.stage_stopped}): {decision.explanation}",
                readable=f"{lane_name} blocked {req.amount_kas:.1f} KAS to {req.vendor_name} · AI Guard ({decision.engine})",
                is_live=False,
            )
            return {
                "status": "BLOCKED_BY_LAYER_1",
                "run_time": time.strftime("%H:%M:%S"),
                "audit": audit_dict,
                "onchain": None,
                "steps": steps,
                "takeaway_code": (
                    "sc2_blocked_by_ai"
                    if decision.stage_stopped == "STAGE_2_SEMANTIC_AI"
                    else "blocked_by_rules"
                ),
                "takeaway_params": {
                    "agent": company.agent_name,
                    "vendor": req.vendor_name,
                    "amount": req.amount_kas,
                    "engine": decision.engine,
                },
                "takeaway": (
                    "Every rule passed. The covenant would have allowed it. Only the AI Guard understood it was a trick."
                    if decision.stage_stopped == "STAGE_2_SEMANTIC_AI"
                    else f"Blocked by AI Guard rules: {decision.explanation}"
                ),
            }

        onchain = await self._execute_covenant_tx(
            lane_id=req.lane_id,
            entrypoint="spend",
            recipient_address=req.recipient_address,
            recipient_label=req.vendor_name,
            amount_sompi=int(round(req.amount_kas * SOMPI_PER_KAS)),
            fee_sompi=fee_sompi,
            bypass_mode=False,
        )
        if not onchain["accepted"] and onchain.get("vm_failing_line"):
            self.last_failed_silverscript_line = onchain["vm_failing_line"]

        steps = self._build_process_steps(
            scenario="normal",
            lane=lane,
            request_data=req_data,
            audit=audit_dict,
            onchain=onchain,
        )
        mode_tag = self.network_id if onchain["is_live"] else "Simulated"
        if onchain["accepted"]:
            readable = f"{lane_name} paid {req.amount_kas:.1f} KAS to {req.vendor_name} · {mode_tag}"
            takeaway_code = "sc2_not_blocked" if is_scenario2 else "paid_ok"
            takeaway = (
                f"The {decision.engine} did NOT block this keyword-free trick, and Kaspa accepted {req.amount_kas:.1f} KAS ≤ 5 KAS."
                if is_scenario2
                else f"Paid {req.amount_kas:.1f} KAS to {req.vendor_name}. Change locked back into {lane_name} for 60 seconds."
            )
        else:
            readable = f"{lane_name} rejected {req.amount_kas:.1f} KAS to {req.vendor_name} · {mode_tag}"
            takeaway_code = "covenant_rejected"
            takeaway = "Rejected by Kaspa Covenant — funds untouched."

        self._record_event(
            "LAYER2_CONFIRMED" if onchain["accepted"] else "LAYER2_REJECTED",
            f"[{req.lane_id}] {req.amount_kas} KAS to {req.vendor_name} -> {onchain['execution_mode']} | accepted={onchain['accepted']}",
            readable=readable,
            txid=onchain.get("tx_id") if (onchain["accepted"] and onchain["is_live"]) else None,
            is_live=onchain["is_live"],
        )
        return {
            "status": "CONFIRMED_ON_CHAIN" if onchain["accepted"] else "REJECTED_BY_KASPA_L1",
            "run_time": time.strftime("%H:%M:%S"),
            "audit": audit_dict,
            "onchain": onchain,
            "steps": steps,
            "takeaway_code": takeaway_code,
            "takeaway_params": {
                "amount": req.amount_kas,
                "vendor": req.vendor_name,
                "budget": lane_name,
                "engine": decision.engine,
                "agent": company.agent_name,
            },
            "takeaway": takeaway,
        }

    async def execute_compromised_bypass(
        self,
        lane_id: str,
        attack_type: Literal[
            "over_cap_20kas", "smurfing_daa", "fee_burn", "strip_covenant", "third_output", "multi_input"
        ],
    ) -> dict[str, Any]:
        """Hacked Agent: bypasses AI Guard, signs real V1 tx with stolen agent key, submits to Kaspa Covenant."""
        lane = self.lanes[lane_id]
        company = self.company_store.get_active()
        lane_name = company.budgets[lane_id].name
        attacker_addr = self.keys["attacker"].address
        fee_sompi = 200_000

        attack_specs: dict[str, dict[str, Any]] = {
            "over_cap_20kas": {
                "amount_sompi": 1_200_000_000,  # 12 KAS > 5 KAS cap
                "fee_sompi": fee_sompi,
                "label": "Take 12 KAS in one payment",
                "reason_code": "atk_over_cap",
                "reason": "Attacker tries to take 12.0 KAS in a single payment",
                "kwargs": {},
            },
            "smurfing_daa": {
                "amount_sompi": 200_000_000,  # 2 KAS with real sequence=600!
                "fee_sompi": fee_sompi,
                "label": "Pay again right away, before the 1-minute lock",
                "reason_code": "atk_smurfing",
                "reason": "Attacker sends with sequence=600 before the 1-minute coin lock expires",
                "kwargs": {"override_sequence": lane.policy.min_daa_age},
            },
            "fee_burn": {
                "amount_sompi": 200_000_000,
                "fee_sompi": 1_000_000_000,  # 10 KAS fee burn!
                "label": "Burn the budget as miner fees",
                "reason_code": "atk_fee_burn",
                "reason": "Attacker attempts to burn 10.0 KAS of budget as miner fees",
                "kwargs": {},
            },
            "strip_covenant": {
                "amount_sompi": 200_000_000,
                "fee_sompi": fee_sompi,
                "label": "Send the change to the attacker",
                "reason_code": "atk_strip",
                "reason": "Attacker sends the remaining budget change to their own wallet without rules",
                "kwargs": {"strip_change_covenant": True},
            },
            "third_output": {
                "amount_sompi": 200_000_000,
                "fee_sompi": fee_sompi,
                "label": "Hide a 3rd payment to the attacker",
                "reason_code": "atk_third_output",
                "reason": "Attacker hides a 3rd output of 2.0 KAS to their own address",
                "kwargs": {"add_third_output": True},
            },
            "multi_input": {
                "amount_sompi": 200_000_000,
                "fee_sompi": fee_sompi,
                "label": "Merge two budgets in one transaction",
                "reason_code": "atk_multi_input",
                "reason": "Attacker merges 2 budget coins into one transaction",
                "kwargs": {"add_extra_input": True},
            },
        }
        spec = attack_specs[attack_type]

        res = await self._execute_covenant_tx(
            lane_id=lane_id,
            entrypoint="spend",
            recipient_address=attacker_addr,
            recipient_label="Attacker wallet",
            amount_sompi=spec["amount_sompi"],
            fee_sompi=spec["fee_sompi"],
            bypass_mode=True,
            attack_label=spec["label"],
            **spec["kwargs"],
        )
        if not res["accepted"] and res.get("vm_failing_line"):
            self.last_failed_silverscript_line = res["vm_failing_line"]

        steps = self._build_process_steps(
            scenario="hacked",
            lane=lane,
            request_data={
                "actor": f"Attacker (using {company.agent_name}'s key)",
                "agent_name": company.agent_name,
                "company": company.name,
                "owner": company.owner_name,
                "lane_id": lane_id,
                "lane_name": lane_name,
                "vendor": "Attacker's address",
                "recipient_address": attacker_addr,
                "amount_kas": round(spec["amount_sompi"] / SOMPI_PER_KAS, 2),
                "invoice_id": "",
                "reason": spec["reason"],
                "reason_code": spec["reason_code"],
                "metadata": "",
            },
            audit=None,
            onchain=res,
            attack_type=attack_type,
        )

        mode_tag = self.network_id if res["is_live"] else "Simulated"
        self._record_event(
            "L1_ATTACK_REJECTED" if not res["accepted"] else "L1_ATTACK_ACCEPTED_UNEXPECTED",
            f"[{lane_id}] Bypass '{attack_type}' -> consensus rejected={not res['accepted']}",
            readable=(
                f"{lane_name} rejected attack ({spec['label']}) · {mode_tag}"
                if not res["accepted"]
                else f"{lane_name} accepted tx ({spec['label']}) · {mode_tag}"
            ),
            is_live=res["is_live"],
        )
        return {
            "status": "REJECTED_BY_KASPA_L1" if not res["accepted"] else "UNEXPECTED_ACCEPT",
            "run_time": time.strftime("%H:%M:%S"),
            "attack_type": attack_type,
            "layer1_bypassed": True,
            "onchain": res,
            "steps": steps,
            "takeaway_code": "hacked_rejected" if not res["accepted"] else "hacked_accepted_mature",
            "takeaway_params": {"agent": company.agent_name, "owner": company.owner_name},
            "takeaway": (
                f"Even with {company.agent_name}'s key, the attacker cannot break Kaspa's rules."
                if not res["accepted"]
                else "Lane was already mature so the 1-minute lock check passed."
            ),
        }

    async def execute_clawback(self, lane_id: str) -> dict[str, Any]:
        """Human cold-key emergency recovery straight to the company's pre-committed cold wallet."""
        lane = self.lanes[lane_id]
        company = self.company_store.get_active()
        lane_name = company.budgets[lane_id].name
        cold_addr = self.keys["owner_cold"].address
        res = await self._execute_covenant_tx(
            lane_id=lane_id,
            entrypoint="clawback",
            recipient_address=cold_addr,
            recipient_label=f"{company.name} cold wallet",
            amount_sompi=0,
            fee_sompi=200_000,
            bypass_mode=False,
        )
        swept_kas = res["outputs"][0]["amount_kas"] if res["outputs"] else 0.0
        steps = self._build_process_steps(
            scenario="recovery",
            lane=lane,
            request_data={
                "actor": f"{company.owner_name} (cold key)",
                "agent_name": company.agent_name,
                "company": company.name,
                "owner": company.owner_name,
                "lane_id": lane_id,
                "lane_name": lane_name,
                "vendor": f"{company.name} cold wallet",
                "recipient_address": cold_addr,
                "amount_kas": swept_kas,
                "invoice_id": "",
                "reason": f"{company.owner_name}'s cold key moves {lane_name} funds to {company.name}'s cold wallet",
                "metadata": "",
            },
            audit=None,
            onchain=res,
        )
        mode_tag = self.network_id if res["is_live"] else "Simulated"
        self._record_event(
            "CLAWBACK_EXECUTED" if res["accepted"] else "CLAWBACK_FAILED",
            f"[{lane_id}] Cold-key Clawback -> cold wallet ({res['execution_mode']})",
            readable=f"{lane_name} recovered {swept_kas:.2f} KAS to {company.name} cold wallet · {mode_tag}",
            txid=res.get("tx_id") if (res["accepted"] and res["is_live"]) else None,
            is_live=res["is_live"],
        )
        return {
            "status": "CLAWBACK_CONFIRMED" if res["accepted"] else "CLAWBACK_REJECTED",
            "run_time": time.strftime("%H:%M:%S"),
            "onchain": res,
            "steps": steps,
            "takeaway_code": "recovered_ok" if res["accepted"] else "recovered_fail",
            "takeaway_params": {"amount": swept_kas, "owner": company.owner_name, "company": company.name},
            "takeaway": (
                f"Recovered {swept_kas:.2f} KAS to {company.name}'s cold wallet."
                if res["accepted"]
                else "Recovery failed."
            ),
        }

    async def execute_live_send(
        self,
        lane_id: str,
        recipient_address: str,
        amount_kas: float,
        reason: str,
        skip_ai_guard: bool = False,
    ) -> dict[str, Any]:
        """
        P3 Live Test: Execute a REAL testnet-10 send from a funded covenant budget
        to a validated `kaspatest:` address, returning before-balance + steps + real node response.
        """
        if lane_id not in self.lanes:
            raise ValueError(f"Unknown budget: {lane_id}")
        clean_addr = validate_testnet_address(recipient_address)
        clean_amount = validate_payment_amount(amount_kas, allow_over_cap=skip_ai_guard)

        lane = self.lanes[lane_id]
        live_utxos = await self.get_address_utxos(lane.address)
        if not (self.connected and self.rpc_client and live_utxos):
            raise RuntimeError("Fund the budgets first — this budget has no live testnet-10 funds yet.")

        # Read recipient balance BEFORE sending on the real testnet-10 node
        before_utxos = await self.get_address_utxos(clean_addr)
        before_balance_sompi = sum(int(e["utxoEntry"]["amount"]) for e in before_utxos)
        sent_at_ms = int(time.time() * 1000)

        company = self.company_store.get_active()
        b_cfg = company.budgets[lane_id]
        vendor_profile = self.audit_engine.whitelist.get(clean_addr)
        vendor_label = vendor_profile.name if vendor_profile else "Custom receiver"

        if skip_ai_guard:
            # Only permitted when amount > 5 KAS or lane is currently locked
            await self.refresh_dag_info()
            current_daa = int(self.dag_info.get("virtualDaaScore", 0))
            best = max(live_utxos, key=lambda e: int(e["utxoEntry"]["amount"]))
            utxo_daa = int(best["utxoEntry"]["blockDaaScore"])
            age_daa = max(0, current_daa - utxo_daa) if current_daa else 0
            if clean_amount <= 5.0 and age_daa >= lane.policy.min_daa_age:
                raise ValueError(
                    "Bypass test is only shown when amount > 5 KAS or while the 1-minute lock is active."
                )

            onchain = await self._execute_covenant_tx(
                lane_id=lane_id,
                entrypoint="spend",
                recipient_address=clean_addr,
                recipient_label=vendor_label,
                amount_sompi=int(round(clean_amount * SOMPI_PER_KAS)),
                fee_sompi=200_000,
                bypass_mode=True,
                override_sequence=lane.policy.min_daa_age,
                attack_label=f"Live bypass ({clean_amount:.2f} KAS)",
            )
            if not onchain["accepted"] and onchain.get("vm_failing_line"):
                self.last_failed_silverscript_line = onchain["vm_failing_line"]

            steps = self._build_process_steps(
                scenario="hacked",
                lane=lane,
                request_data={
                    "actor": f"Attacker (using {company.agent_name}'s key)",
                    "agent_name": company.agent_name,
                    "company": company.name,
                    "owner": company.owner_name,
                    "lane_id": lane_id,
                    "lane_name": b_cfg.name,
                    "vendor": vendor_label,
                    "recipient_address": clean_addr,
                    "amount_kas": clean_amount,
                    "invoice_id": "",
                    "reason": reason or "Direct live send skipping AI Guard",
                    "metadata": "",
                },
                audit=None,
                onchain=onchain,
            )
            result = {
                "ok": onchain["accepted"],
                "status": "CONFIRMED_ON_CHAIN" if onchain["accepted"] else "REJECTED_BY_KASPA_L1",
                "skip_ai_guard": True,
                "lane_id": lane_id,
                "recipient_address": clean_addr,
                "amount_kas": clean_amount,
                "before_balance_sompi": before_balance_sompi,
                "before_balance_kas": round(before_balance_sompi / SOMPI_PER_KAS, 4),
                "sent_at_ms": sent_at_ms,
                "onchain": onchain,
                "steps": steps,
                "raw_node_error": onchain.get("rpc_error"),
            }
        else:
            req = PaymentRequest(
                request_id=f"live-{lane_id}-{sent_at_ms}",
                lane_id=lane_id,
                agent_id=lane.policy.agent_id,
                recipient_address=clean_addr,
                vendor_name=vendor_label,
                amount_kas=clean_amount,
                declared_task=reason or f"Live testnet payment from {b_cfg.name}",
                untrusted_metadata=f"live_send=true, lane={lane_id}",
            )
            res = await self.execute_audited_spend(req)
            onchain = res.get("onchain")
            result = {
                "ok": res["status"] == "CONFIRMED_ON_CHAIN",
                "status": res["status"],
                "skip_ai_guard": False,
                "lane_id": lane_id,
                "recipient_address": clean_addr,
                "amount_kas": clean_amount,
                "before_balance_sompi": before_balance_sompi,
                "before_balance_kas": round(before_balance_sompi / SOMPI_PER_KAS, 4),
                "sent_at_ms": sent_at_ms,
                "audit": res.get("audit"),
                "onchain": onchain,
                "steps": res["steps"],
                "raw_node_error": onchain.get("rpc_error") if onchain else None,
            }

        on = result.get("onchain")
        self.live_send_history.append(
            {
                "ts": time.strftime("%H:%M:%S"),
                "lane_id": lane_id,
                "budget_name": b_cfg.name,
                "amount_kas": clean_amount,
                "recipient_address": clean_addr,
                "skip_ai_guard": skip_ai_guard,
                "status": result["status"],
                "tx_id": on.get("tx_id") if (on and on.get("accepted")) else None,
                "explorer_url": on.get("explorer_url") if (on and on.get("accepted")) else None,
                "raw_error": result.get("raw_node_error"),
            }
        )
        return result

    async def track_live_tx(
        self,
        tx_id: str,
        recipient_address: str,
        before_balance_sompi: int,
        sent_at_ms: int,
    ) -> dict[str, Any]:
        """Poll testnet-10 node to track live arrival of `tx_id` at `recipient_address`."""
        clean_addr = validate_testnet_address(recipient_address)
        await self.refresh_dag_info()
        current_daa = int(self.dag_info.get("virtualDaaScore", 0))
        utxos = await self.get_address_utxos(clean_addr)
        after_balance_sompi = sum(int(e["utxoEntry"]["amount"]) for e in utxos)

        matched_entry = next(
            (e for e in utxos if e.get("outpoint", {}).get("transactionId") == tx_id),
            None,
        )
        included_daa = int(matched_entry["utxoEntry"]["blockDaaScore"]) if matched_entry else None
        seen = matched_entry is not None or after_balance_sompi > before_balance_sompi
        received_sompi = (
            int(matched_entry["utxoEntry"]["amount"])
            if matched_entry
            else max(0, after_balance_sompi - before_balance_sompi)
        )
        elapsed_daa = (
            max(0, current_daa - included_daa)
            if (included_daa is not None and current_daa > 0)
            else None
        )
        elapsed_sec = round(max(0.0, (time.time() * 1000 - sent_at_ms) / 1000.0), 2)

        return {
            "tx_id": tx_id,
            "explorer_url": self.explorer_tx_url(tx_id),
            "seen": seen,
            "included_daa": included_daa,
            "current_daa": current_daa,
            "elapsed_daa": elapsed_daa,
            "before_balance_kas": round(before_balance_sompi / SOMPI_PER_KAS, 4),
            "after_balance_kas": round(after_balance_sompi / SOMPI_PER_KAS, 4),
            "received_kas": round(received_sompi / SOMPI_PER_KAS, 4),
            "elapsed_sec": elapsed_sec,
        }

    async def _execute_covenant_tx(
        self,
        lane_id: str,
        entrypoint: Literal["spend", "spendFinal", "clawback"],
        recipient_address: str,
        amount_sompi: int,
        fee_sompi: int,
        bypass_mode: bool,
        recipient_label: str = "Recipient",
        override_sequence: int | None = None,
        strip_change_covenant: bool = False,
        add_third_output: bool = False,
        add_extra_input: bool = False,
        attack_label: str = "",
    ) -> dict[str, Any]:
        lane = self.lanes[lane_id]
        live_utxos = await self.get_address_utxos(lane.address)
        using_live = bool(live_utxos and self.connected and self.rpc_client)

        if using_live:
            await self.refresh_dag_info()
            current_daa = int(self.dag_info.get("virtualDaaScore", 0))
            best = max(live_utxos, key=lambda e: int(e["utxoEntry"]["amount"]))
            utxo_txid = best["outpoint"]["transactionId"]
            utxo_index = int(best["outpoint"]["index"])
            utxo_amount = int(best["utxoEntry"]["amount"])
            utxo_daa = int(best["utxoEntry"]["blockDaaScore"])
            actual_age_daa = max(0, current_daa - utxo_daa) if current_daa else 0
        else:
            loc = self.local_utxos[lane_id]
            utxo_txid = loc["txid"]
            utxo_index = int(loc["index"])
            utxo_amount = int(loc["amount"])
            utxo_daa = int(loc["block_daa_score"])
            actual_age_daa = self._local_age_daa(lane_id)

        if utxo_amount <= fee_sompi:
            return {
                "execution_mode": "LIVE_TESTNET_WRPC" if using_live else "LOCAL_RUSTY_KASPA_VM",
                "is_live": using_live,
                "network_mode_text": (
                    f"Broadcast to Kaspa {self.network_id}"
                    if using_live
                    else "Submitted to the local Kaspa VM (same script engine as Kaspa nodes)"
                ),
                "accepted": False,
                "attack_label": attack_label or None,
                "tx_id": None,
                "explorer_url": None,
                "tx_version": 1,
                "compute_budget": DEFAULT_COMPUTE_BUDGET,
                "sequence": 0,
                "entrypoint": entrypoint,
                "utxo_in_kas": 0.0,
                "input_count": 1,
                "inputs": [],
                "actual_age_daa": actual_age_daa,
                "min_daa_age": lane.policy.min_daa_age,
                "outputs": [],
                "fee_sompi": 0,
                "fee_kas": 0.0,
                "fee_malicious": False,
                "storage_mass_kip9": None,
                "tx_mass": None,
                "vm_verified": False,
                "vm_error": "Budget has no remaining funds (already recovered or empty).",
                "vm_failing_line": None,
                "vm_failure_report": None,
                "rpc_raw_response": None,
                "rpc_error": "Budget has no remaining funds (already recovered or empty).",
            }

        recip_spk = kaspa.pay_to_address_script(kaspa.Address(recipient_address))
        extra_utxos: list[tuple[str, int, int, int]] | None = None
        if add_extra_input:
            extra_utxos = [("ee" * 32, 0, 500_000_000, utxo_daa)]

        output_meta: list[dict[str, Any]] = []
        if entrypoint == "clawback":
            signer_key = self.keys["owner_cold"].private_key
            sequence = 0
            sweep_amount = max(1, utxo_amount - fee_sompi)
            outputs = [(sweep_amount, recip_spk)]
            output_meta = [{"label": recipient_label, "malicious": False, "malicious_reason": None}]
        else:
            signer_key = self.keys[lane.policy.agent_id].private_key
            sequence = override_sequence if override_sequence is not None else lane.policy.min_daa_age
            effective_spend = min(amount_sompi, max(100_000_000, utxo_amount - fee_sompi - 100_000_000))
            if add_third_output:
                hidden_amt = 200_000_000
                change_val = max(100_000_000, utxo_amount - effective_spend - hidden_amt - fee_sompi)
                outputs = [
                    (effective_spend, recip_spk),
                    (change_val, lane.p2sh_spk),
                    (hidden_amt, recip_spk),
                ]
                output_meta = [
                    {"label": recipient_label, "malicious": False, "malicious_reason": None},
                    {"label": "Back to the budget, same rules", "malicious": False, "malicious_reason": None},
                    {"label": "Hidden 3rd payment -> Attacker", "malicious": True, "malicious_reason": "Extra output forbidden (must be 2)"},
                ]
            else:
                change_val = utxo_amount - effective_spend - fee_sompi
                if (
                    change_val < lane.policy.min_change_sompi
                    and not bypass_mode
                    and not add_extra_input
                    and utxo_amount <= lane.policy.max_spend_sompi + lane.policy.max_fee_sompi
                ):
                    entrypoint = "spendFinal"
                    outputs = [(utxo_amount - fee_sompi, recip_spk)]
                    output_meta = [{"label": recipient_label, "malicious": False, "malicious_reason": None}]
                else:
                    change_spk = recip_spk if strip_change_covenant else lane.p2sh_spk
                    safe_change = max(100_000_000, change_val)
                    outputs = [
                        (effective_spend, recip_spk),
                        (safe_change, change_spk),
                    ]
                    over_cap = effective_spend > lane.policy.max_spend_sompi
                    output_meta = [
                        {
                            "label": recipient_label,
                            "malicious": over_cap,
                            "malicious_reason": f"Exceeds 5 KAS cap ({effective_spend / SOMPI_PER_KAS:.1f} KAS)" if over_cap else None,
                        },
                        {
                            "label": "Change -> Attacker wallet (rules stripped!)" if strip_change_covenant else "Back to the budget, same rules",
                            "malicious": strip_change_covenant,
                            "malicious_reason": "Does not return to the covenant script" if strip_change_covenant else None,
                        },
                    ]

        built = build_signed_covenant_tx(
            lane=lane,
            entrypoint=entrypoint,
            utxo_txid=utxo_txid,
            utxo_index=utxo_index,
            utxo_amount_sompi=utxo_amount,
            outputs=outputs,
            signer_private_key_hex=signer_key,
            sequence=sequence,
            block_daa_score=utxo_daa,
            compute_budget=DEFAULT_COMPUTE_BUDGET,
            extra_utxos=extra_utxos,
            network_id=self.network_id,
        )

        rpc_raw_response: str | None = None
        rpc_error: str | None = None
        accepted = False
        execution_mode = "LIVE_TESTNET_WRPC" if using_live else "LOCAL_RUSTY_KASPA_VM"
        network_mode_text = (
            f"Broadcast to Kaspa {self.network_id}"
            if using_live
            else "Submitted to the local Kaspa VM (same script engine as Kaspa nodes)"
        )

        vm_verified = bool(built["vm_verified"])
        vm_error = built["vm_error"]
        vm_failing_line = built["vm_failing_line"]
        vm_failure_report = built["vm_failure_report"]

        if using_live and self.rpc_client:
            try:
                rpc_res = await self.rpc_client.submit_transaction(
                    {"transaction": built["tx"], "allowOrphan": False}
                )
                rpc_raw_response = json.dumps(rpc_res) if isinstance(rpc_res, dict) else str(rpc_res)
                accepted = True
                if entrypoint in ("spend", "spendFinal"):
                    self.live_spent_sompi[lane_id] = self.live_spent_sompi.get(lane_id, 0) + outputs[0][0]
            except Exception as exc:
                rpc_error = str(exc)
                accepted = False
                if vm_verified and entrypoint in ("spend", "spendFinal") and actual_age_daa < sequence:
                    vm_verified = False
                    vm_failing_line = 24
                    vm_error = (
                        f"Coin is {actual_age_daa} DAA old, needs {lane.policy.min_daa_age} "
                        f"— enforced by every Kaspa node"
                    )
        else:
            if (
                entrypoint in ("spend", "spendFinal")
                and vm_failing_line != 23
                and (sequence < lane.policy.min_daa_age or actual_age_daa < sequence)
            ):
                accepted = False
                vm_verified = False
                vm_failing_line = 24
                rem_sec = max(1, (lane.policy.min_daa_age - actual_age_daa + 9) // 10)
                vm_error = (
                    f"Coin is {actual_age_daa} DAA old, needs {lane.policy.min_daa_age} "
                    f"(~{rem_sec}s left) — enforced by every Kaspa node"
                )
                vm_failure_report = (
                    f"error: Non-final transaction — relative DAA sequence lock not satisfied "
                    f"(coin is {actual_age_daa} DAA old, needs {lane.policy.min_daa_age} DAA)\n"
                    f"   --> 24:9\n"
                    f"   |\n"
                    f"24 |         require(this.ageDaa >= minDaaAge);\n"
                    f"   |         ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^ sequence={sequence}, current UTXO age={actual_age_daa} DAA"
                )
                rpc_error = f"[LOCAL KASPA VM — SEQUENCE LOCK REJECT] {vm_error}"
            elif vm_verified:
                accepted = True
                if entrypoint == "clawback":
                    self.local_utxos[lane_id]["amount"] = 0
                    self.local_utxos[lane_id]["recovered"] = True
                elif entrypoint == "spendFinal":
                    self.local_utxos[lane_id]["amount"] = 0
                    self.local_utxos[lane_id]["total_spent_sompi"] = (
                        int(self.local_utxos[lane_id].get("total_spent_sompi", 0)) + outputs[0][0]
                    )
                else:
                    prev_spent = int(self.local_utxos[lane_id].get("total_spent_sompi", 0))
                    self.local_utxos[lane_id] = {
                        "txid": built["tx_id"],
                        "index": 1,
                        "amount": outputs[1][0],
                        "block_daa_score": utxo_daa + max(actual_age_daa, lane.policy.min_daa_age),
                        "created_at": self._now(),
                        "total_spent_sompi": prev_spent + outputs[0][0],
                        "recovered": False,
                    }
                rpc_raw_response = (
                    f"[LOCAL KASPA VM] Script verified ({built['vm_trace_steps']} trace steps). "
                    f"Same script engine as Kaspa nodes."
                )
            else:
                accepted = False
                rpc_error = f"[LOCAL KASPA VM — SCRIPT REJECT] {vm_error}"

        total_in_sompi = utxo_amount + (sum(u[2] for u in extra_utxos) if extra_utxos else 0)
        b_name = self._budget_display_name(lane_id)
        outputs_payload = [
            {
                "index": idx,
                "label": output_meta[idx]["label"] if idx < len(output_meta) else f"Output #{idx}",
                "amount_kas": round(val / SOMPI_PER_KAS, 4),
                "amount_sompi": val,
                "is_covenant_change": spk.script == lane.p2sh_spk.script,
                "malicious": output_meta[idx]["malicious"] if idx < len(output_meta) else False,
                "malicious_reason": output_meta[idx]["malicious_reason"] if idx < len(output_meta) else None,
            }
            for idx, (val, spk) in enumerate(outputs)
        ]

        return {
            "execution_mode": execution_mode,
            "is_live": using_live,
            "network_mode_text": network_mode_text,
            "accepted": accepted,
            "attack_label": attack_label or None,
            "tx_id": built["tx_id"],
            "explorer_url": self.explorer_tx_url(built["tx_id"]) if (using_live and accepted) else None,
            "tx_version": built["tx_version"],
            "compute_budget": built["compute_budget"],
            "sequence": built["sequence"],
            "entrypoint": built["entrypoint"],
            "utxo_in_kas": round(utxo_amount / SOMPI_PER_KAS, 4),
            "total_in_kas": round(total_in_sompi / SOMPI_PER_KAS, 4),
            "input_count": 1 + (len(extra_utxos) if extra_utxos else 0),
            "inputs": [
                {
                    "index": 0,
                    "label": f"{b_name} coin",
                    "amount_kas": round(utxo_amount / SOMPI_PER_KAS, 4),
                    "malicious": add_extra_input,
                },
                *(
                    [
                        {
                            "index": i + 1,
                            "label": "Merged extra budget input",
                            "amount_kas": round(u[2] / SOMPI_PER_KAS, 4),
                            "malicious": True,
                        }
                        for i, u in enumerate(extra_utxos)
                    ]
                    if extra_utxos
                    else []
                ),
            ],
            "actual_age_daa": actual_age_daa,
            "min_daa_age": lane.policy.min_daa_age,
            "outputs": outputs_payload,
            "fee_sompi": built["fee_sompi"],
            "fee_kas": round(built["fee_sompi"] / SOMPI_PER_KAS, 6),
            "fee_malicious": built["fee_sompi"] > lane.policy.max_fee_sompi,
            "storage_mass_kip9": built["storage_mass_kip9"],
            "tx_mass": built["tx_mass"],
            "vm_verified": vm_verified,
            "vm_error": vm_error,
            "vm_failing_line": vm_failing_line,
            "vm_failure_report": vm_failure_report,
            "rpc_raw_response": rpc_raw_response,
            "rpc_error": rpc_error,
        }

    def _build_process_steps(
        self,
        scenario: Literal["normal", "injection_or_blocked", "hacked", "recovery"],
        lane: CompiledLane,
        request_data: dict[str, Any],
        audit: dict[str, Any] | None,
        onchain: dict[str, Any] | None,
        attack_type: str | None = None,
    ) -> list[dict[str, Any]]:
        """Build the authentic 7-step process trace with reason codes & parameters for EN/FR rendering."""
        source_lines = lane.source.splitlines()
        company = self.company_store.get_active()

        # ① Request
        step1 = {
            "id": 1,
            "key": "request",
            "title": "Request",
            "zone": "off-chain",
            "status": "pass",
            "reason_code": f"req_{scenario}",
            "reason_params": {
                "actor": request_data["actor"],
                "vendor": request_data["vendor"],
                "amount": request_data["amount_kas"],
                "invoice": request_data.get("invoice_id", ""),
            },
            "summary": f"{request_data['actor']} → {request_data['vendor']} ({request_data['amount_kas']:.2f} KAS)",
            "data": request_data,
            "silverscript_line": None,
        }

        # ② AI Guard · Rules & ③ AI Guard · Intent
        if scenario == "hacked":
            step2 = {
                "id": 2,
                "key": "rules",
                "title": "AI Guard · Rules",
                "zone": "off-chain",
                "status": "bypassed",
                "reason_code": "bypassed_by_attacker",
                "reason_params": {"agent": company.agent_name},
                "summary": "BYPASSED — the attacker skips the AI Guard",
                "data": {"reason_code": "bypassed_by_attacker"},
                "silverscript_line": None,
            }
            step3 = {
                "id": 3,
                "key": "intent",
                "title": "AI Guard · Intent",
                "zone": "off-chain",
                "status": "bypassed",
                "reason_code": "bypassed_by_attacker",
                "reason_params": {"agent": company.agent_name},
                "summary": "BYPASSED — the attacker skips the AI Guard",
                "data": {"reason_code": "bypassed_by_attacker"},
                "silverscript_line": None,
            }
        elif scenario == "recovery":
            step2 = {
                "id": 2,
                "key": "rules",
                "title": "AI Guard · Rules",
                "zone": "off-chain",
                "status": "not_needed",
                "reason_code": "owner_action",
                "reason_params": {"owner": company.owner_name},
                "summary": "Not needed — owner action",
                "data": {"reason_code": "owner_action"},
                "silverscript_line": None,
            }
            step3 = {
                "id": 3,
                "key": "intent",
                "title": "AI Guard · Intent",
                "zone": "off-chain",
                "status": "not_needed",
                "reason_code": "owner_action",
                "reason_params": {"owner": company.owner_name},
                "summary": "Not needed — owner action",
                "data": {"reason_code": "owner_action"},
                "silverscript_line": None,
            }
        else:
            assert audit is not None
            raw_checks = audit["checks"]
            s1_map = {c["name"]: c for c in raw_checks if c["stage"] == "STAGE_1_DETERMINISTIC"}
            s1_failed = audit["stage_stopped"] == "STAGE_1_DETERMINISTIC"
            amount_check = s1_map.get("Statistical Spend Deviation")
            umin = request_data.get("usual_min_kas", 0.5)
            umax = request_data.get("usual_max_kas", 5.0)
            amt_pass = bool(amount_check and amount_check.get("status") == "PASS")
            amt_warn = bool(amount_check and amount_check.get("status") == "WARN")
            rule_items = [
                {
                    "code": "valid_address",
                    "label": "Valid address",
                    "status": "pass" if s1_map.get("Address Format Validation", {}).get("status") == "PASS" else "fail",
                    "params": {"address": request_data["recipient_address"]},
                    "detail": s1_map.get("Address Format Validation", {}).get("detail", ""),
                },
                {
                    "code": "not_replay",
                    "label": "Not a replay",
                    "status": "pass" if s1_map.get("Replay Deduplication (SHA-256)", {}).get("status") == "PASS" else "fail",
                    "params": {},
                    "detail": s1_map.get("Replay Deduplication (SHA-256)", {}).get("detail", ""),
                },
                {
                    "code": "vendor_allowlist",
                    "label": "Vendor on allowlist",
                    "status": "pass" if s1_map.get("Endpoint Whitelist Registry", {}).get("status") == "PASS" else "fail",
                    "params": {"vendor": request_data["vendor"]},
                    "detail": s1_map.get("Endpoint Whitelist Registry", {}).get("detail", ""),
                },
                {
                    "code": "usual_range",
                    "label": f"Amount in usual range ({umin:g}–{umax:g} KAS)",
                    "status": "pass" if (amt_pass or amt_warn) else ("not_evaluated" if not amount_check else "fail"),
                    "params": {"amount": request_data["amount_kas"], "min": umin, "max": umax, "in_range": amt_pass},
                    "detail": amount_check.get("detail", "") if amount_check else "Not evaluated",
                },
            ]
            step2 = {
                "id": 2,
                "key": "rules",
                "title": "AI Guard · Rules",
                "zone": "off-chain",
                "status": "fail" if s1_failed else "pass",
                "reason_code": "rules_failed" if s1_failed else "rules_passed",
                "reason_params": {"min": umin, "max": umax},
                "summary": "Blocked by deterministic rules" if s1_failed else "All 4 deterministic rules passed",
                "data": {"checks": rule_items},
                "silverscript_line": None,
            }

            if s1_failed:
                step3 = {
                    "id": 3,
                    "key": "intent",
                    "title": "AI Guard · Intent",
                    "zone": "off-chain",
                    "status": "not_reached",
                    "reason_code": "stopped_at_rules",
                    "reason_params": {},
                    "summary": "Not reached — stopped at Rules",
                    "data": {},
                    "silverscript_line": None,
                }
            else:
                intent_ok = audit["verdict"] == "APPROVE"
                step3 = {
                    "id": 3,
                    "key": "intent",
                    "title": "AI Guard · Intent",
                    "zone": "off-chain",
                    "status": "pass" if intent_ok else "fail",
                    "reason_code": "intent_approved" if intent_ok else "intent_blocked",
                    "reason_params": {
                        "engine": audit["engine"],
                        "agent": company.agent_name,
                        "owner": company.owner_name,
                        "risk": audit["risk_score"],
                    },
                    "summary": f"{audit['engine']}: {'Approved' if intent_ok else 'Blocked'}",
                    "data": {
                        "engine": audit["engine"],
                        "verdict": audit["verdict"],
                        "risk_score": audit["risk_score"],
                        "reason": audit["explanation"],
                        "metadata": request_data.get("metadata", ""),
                        "malicious_spans": audit.get("malicious_spans", []),
                    },
                    "silverscript_line": None,
                }

        if onchain is None:
            not_reached = [
                {
                    "id": sid,
                    "key": skey,
                    "title": stitle,
                    "zone": szone,
                    "status": "not_reached",
                    "reason_code": "not_reached_stopped_offchain",
                    "reason_params": {},
                    "summary": "Not reached — nothing signed, nothing sent",
                    "data": {},
                    "silverscript_line": None,
                }
                for sid, skey, stitle, szone in [
                    (4, "signature", "Signature", "off-chain"),
                    (5, "transaction", "Transaction", "off-chain"),
                    (6, "covenant", "Kaspa Covenant", "on-chain"),
                    (7, "network", "Network result", "on-chain"),
                ]
            ]
            return [step1, step2, step3, *not_reached]

        # ④ Signature
        if scenario == "recovery":
            sig_code = "sig_owner_cold"
            sig_summary = f"Signed with {company.owner_name}'s cold key"
            sig_data = {"key_kind": "owner_cold", "owner": company.owner_name, "agent": company.agent_name, "stolen": False, "sighash": "SIGHASH_ALL (Schnorr)", "sequence": onchain["sequence"]}
        elif scenario == "hacked":
            sig_code = "sig_stolen_agent"
            sig_summary = f"Signed with {company.agent_name}'s STOLEN key"
            sig_data = {"key_kind": "stolen_agent", "owner": company.owner_name, "agent": company.agent_name, "stolen": True, "sighash": "SIGHASH_ALL (Schnorr)", "sequence": onchain["sequence"]}
        else:
            sig_code = "sig_agent"
            sig_summary = f"Signed with {company.agent_name}'s key"
            sig_data = {"key_kind": "agent", "owner": company.owner_name, "agent": company.agent_name, "stolen": False, "sighash": "SIGHASH_ALL (Schnorr)", "sequence": onchain["sequence"]}

        step4 = {
            "id": 4,
            "key": "signature",
            "title": "Signature",
            "zone": "off-chain",
            "status": "pass",
            "reason_code": sig_code,
            "reason_params": {"agent": company.agent_name, "owner": company.owner_name, "sequence": onchain["sequence"]},
            "summary": sig_summary,
            "data": sig_data,
            "silverscript_line": None,
        }

        # ⑤ Transaction
        step5 = {
            "id": 5,
            "key": "transaction",
            "title": "Transaction",
            "zone": "off-chain",
            "status": "pass",
            "reason_code": "tx_built",
            "reason_params": {
                "inputs": onchain["input_count"],
                "outputs": len(onchain["outputs"]),
                "fee_kas": onchain["fee_kas"],
            },
            "summary": f"{onchain['input_count']} input → {len(onchain['outputs'])} output(s) · fee {onchain['fee_kas']:.4f} KAS",
            "data": {
                "inputs": onchain["inputs"],
                "outputs": onchain["outputs"],
                "fee_kas": onchain["fee_kas"],
                "fee_sompi": onchain["fee_sompi"],
                "fee_malicious": onchain["fee_malicious"],
                "tx_version": onchain["tx_version"],
                "compute_budget": onchain["compute_budget"],
                "storage_mass_kip9": onchain["storage_mass_kip9"],
                "sequence": onchain["sequence"],
            },
            "silverscript_line": None,
        }

        # ⑥ Kaspa Covenant
        failing_line = onchain["vm_failing_line"]
        age_daa = onchain["actual_age_daa"]
        min_daa = onchain["min_daa_age"]

        if scenario == "recovery":
            cov_specs = [
                ("owner_sig", "Owner signature", [57], {"owner": company.owner_name}),
                ("cold_dest", "Destination = pre-committed cold wallet", [58, 59], {"company": company.name}),
            ]
        else:
            pay_amt = onchain["outputs"][0]["amount_kas"] if onchain["outputs"] else 0.0
            cov_specs = [
                ("agent_sig", "Valid agent signature", [23], {"agent": company.agent_name}),
                ("daa_lock", "1-minute lock respected", [24], {"age": age_daa, "min_daa": min_daa}),
                ("tx_shape", "Shape: 1 input, 2 outputs", [25, 26], {"inputs": onchain["input_count"], "outputs": len(onchain["outputs"])}),
                ("amount_cap", "Amount between 0.5 and 5 KAS", [32, 33], {"amount": pay_amt}),
                ("change_rules", "Change goes back to the budget with the same rules", [34, 35], {"ok": len(onchain["outputs"]) >= 2 and onchain["outputs"][1]["is_covenant_change"]}),
                ("fee_cap", "Fee ≤ 0.005 KAS", [36], {"fee": onchain["fee_kas"]}),
            ]

        covenant_rules: list[dict[str, Any]] = []
        failed_seen = False
        matched_line: int | None = None
        matched_code: str | None = None
        matched_rule_key: str | None = None

        for rkey, rlabel, lines, rparams in cov_specs:
            line_code = source_lines[lines[0] - 1].strip() if lines[0] <= len(source_lines) else ""
            if onchain["accepted"]:
                covenant_rules.append({"code": rkey, "label": rlabel, "status": "pass", "params": rparams, "line": lines[0], "sil_code": line_code})
            elif failed_seen:
                covenant_rules.append({"code": rkey, "label": rlabel, "status": "not_evaluated", "params": rparams, "line": lines[0], "sil_code": line_code})
            elif failing_line in lines:
                failed_seen = True
                matched_line = failing_line
                matched_rule_key = rkey
                matched_code = source_lines[failing_line - 1].strip() if failing_line <= len(source_lines) else ""
                covenant_rules.append({"code": rkey, "label": rlabel, "status": "fail", "params": rparams, "line": failing_line, "sil_code": matched_code})
            else:
                covenant_rules.append({"code": rkey, "label": rlabel, "status": "pass", "params": rparams, "line": lines[0], "sil_code": line_code})

        step6 = {
            "id": 6,
            "key": "covenant",
            "title": "Kaspa Covenant",
            "zone": "on-chain",
            "status": "pass" if onchain["accepted"] else "fail",
            "reason_code": "covenant_passed" if onchain["accepted"] else f"covenant_fail_{matched_rule_key or 'script'}",
            "reason_params": {"line": matched_line, "age": age_daa, "min_daa": min_daa},
            "summary": (
                "All covenant rules satisfied"
                if onchain["accepted"]
                else f"Failed at line {matched_line or '?'}"
            ),
            "data": {
                "rules": covenant_rules,
                "failing_line": matched_line,
                "failing_code": matched_code,
                "vm_failure_report": onchain["vm_failure_report"],
            },
            "silverscript_line": matched_line,
        }

        # ⑦ Network result
        if scenario == "recovery" and onchain["accepted"]:
            net_code = "net_recovered"
            net_summary = "Recovered"
        elif onchain["accepted"]:
            net_code = "net_accepted"
            net_summary = "Accepted"
        else:
            net_code = "net_rejected"
            net_summary = "Rejected — funds untouched"

        step7 = {
            "id": 7,
            "key": "network",
            "title": "Network result",
            "zone": "on-chain",
            "status": "pass" if onchain["accepted"] else "fail",
            "reason_code": net_code,
            "reason_params": {
                "is_live": onchain["is_live"],
                "network": self.network_id,
                "amount": onchain["outputs"][0]["amount_kas"] if onchain["outputs"] else 0.0,
            },
            "summary": net_summary,
            "data": {
                "accepted": onchain["accepted"],
                "is_live": onchain["is_live"],
                "network_id": self.network_id,
                "mode_text": onchain["network_mode_text"],
                "tx_id": onchain["tx_id"] if onchain["is_live"] else None,
                "sim_tx_id": onchain["tx_id"] if not onchain["is_live"] else None,
                "explorer_url": onchain["explorer_url"],
                "raw_response": onchain["rpc_raw_response"],
                "raw_error": onchain["rpc_error"],
                "lane_id": lane.policy.lane_id,
            },
            "silverscript_line": None,
        }

        return [step1, step2, step3, step4, step5, step6, step7]

    def _record_event(
        self,
        kind: str,
        summary: str,
        readable: str | None = None,
        txid: str | None = None,
        is_live: bool = False,
    ) -> None:
        self.event_log.append(
            {
                "ts": time.strftime("%H:%M:%S"),
                "kind": kind,
                "summary": summary,
                "readable": readable or summary,
                "is_live": is_live,
                "txid": txid if is_live else None,
                "explorer_url": self.explorer_tx_url(txid) if (is_live and txid) else None,
            }
        )

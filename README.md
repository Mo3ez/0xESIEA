# KasVault AI — Parallel UTXO Budget Lanes for Autonomous AI Agents on Kaspa L1

> **Build AI on Kaspa Hackathon** · Rusty Kaspa `v2.1.0` · Toccata Native L1 Covenants (SilverScript) · 10 BPS BlockDAG

## The Problem
Autonomous AI agent fleets (GPU compute buyers, real-time oracle consumers, M2M API bots) need high-frequency machine-to-machine payments, yet two blockers stop production adoption:
1. **Unbounded Blast Radius:** Giving a private key to an AI agent means a single indirect prompt injection or server compromise drains the entire treasury instantly. Software-only guardrails fail when the Python/AI server is compromised.
2. **Global-State Contention (EVM):** Dozens of agents sharing a single EVM Treasury smart account collide on nonces and shared state slots.

## Our Defense-in-Depth Architecture on Kaspa L1
- **Parallel UTXO Agent Budget Lanes:** Instead of one global account, treasury funds are split into isolated SilverScript covenant UTXOs (`Lane-Compute`, `Lane-Data`, `Lane-API`). Agents spend their lanes in strict parallel on Kaspa's 10 BPS BlockDAG with zero nonce contention.
- **Layer 1 (Off-Chain, Zero Private Key Access):** Fail-closed hybrid audit pipeline:
  1. *Deterministic Stage (~0 ms):* Kaspa address check, SHA-256 replay deduplication, cryptographic endpoint whitelist, statistical deviation telemetry.
  2. *Isolated Semantic Classifier (Fail-Closed):* Detects subtle indirect prompt injections and task-vs-spend hijacking **below** on-chain limits (e.g., `4.5 KAS <= 5.0 KAS` to an already whitelisted vendor).
- **Layer 2 (On-Chain, Kaspa L1 SilverScript Covenant — `TX_VERSION = 1`, explicit `compute_budget`):**
  Verified directly by Kaspa Proof-of-Work miners via [`contracts/kasvault_lane.sil`](contracts/kasvault_lane.sil):
  1. `checkSig(agentSig, agentPk)` (`SIGHASH_ALL`)
  2. `this.ageDaa >= minDaaAge` (consensus DAA-score rate limit — blocks rapid smurfing at 10 BPS)
  3. `tx.inputs.length == 1` & `tx.outputs.length == 2` (blocks multi-input merges & hidden outputs)
  4. `minSpend <= spendVal <= maxSpend` (hard per-tx cap + KIP-9 dust floor)
  5. `tx.outputs[1].scriptPubKey == this.activeScriptPubKey` & `changeVal >= inputVal - spendVal - maxFee` (mandatory covenant self-replication + anti miner fee-burn)
  6. `spendFinal()` (clean KIP-9 end-of-lane drain) & `clawback(ownerSig)` (separate human cold-key emergency sweep to pre-committed `coldScriptPubKey`).

## Quick Start (Windows PowerShell)
```powershell
cd C:\Users\ART\.gemini\antigravity\scratch\kasvault-ai
.\.venv\Scripts\python.exe -m pytest -v
.\.venv\Scripts\uvicorn.exe app:app --host 127.0.0.1 --port 8000
```
Open **http://127.0.0.1:8000** in your browser.

### Switching from Local Rusty-Kaspa VM to Live Testnet-10 (2 minutes)
1. Open the **"Live Testnet-10 Funding & 1-Click Parallel Lane Deployment"** drawer at the top of the UI.
2. Copy the displayed **Funding Wallet Address** (`kaspatest:q...`).
3. Request free `TKAS` from [https://faucet-tn10.kaspanet.io/](https://faucet-tn10.kaspanet.io/).
4. Click **"Spawn 3 Parallel Covenant Lanes (15 KAS each)"**.
5. Wait ~60 seconds (`600 DAA` at 10 BPS) for lane maturity, then run **Act 1, Act 2, Act 3, and Clawback** live on Kaspa `testnet-10` with real `explorer-tn10.kaspa.org` TXIDs!

## Live vs Roadmap
- **Live today:** Real `kaspa==2.1.0` SilverScript compilation (`350 bytes`, 3 entrypoints), real `TX_VERSION = 1` transactions with `compute_budget`, Schnorr `SIGHASH_ALL` signing, KIP-9 storage mass computation, `testnet-10` wRPC connectivity, local Rusty-Kaspa SilverScript source-level debugger traces, 11 passing automated security tests.
- **Roadmap:** 2-stage DAA-timelock unvaulting for medium-tier spends, KCC-20 stablecoin budget lanes (removing KAS volatility), stateful Toccata `covenantId` Merkle whitelists, and KIP-16 Groth16 ZK policy proofs via vProgs.

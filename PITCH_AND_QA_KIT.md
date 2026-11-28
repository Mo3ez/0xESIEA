# KasVault AI — 3-Minute English Pitch, 5-Slide Blueprint & Jury Q&A Kit

## 5-Slide Blueprint (Keep slides ultra-clean — let the live demo shine!)
1. **Slide 1 (0:00–0:25) — The Problem:** *"AI agents are ready to pay for compute & APIs—nobody dares hand them a private key."* Visual: `Indirect Prompt Injection -> Compromised Agent -> Empty Treasury` + EVM nonce contention diagram.
2. **Slide 2 (0:25–0:55) — KasVault AI Architecture:** 2-layer Defense-in-Depth diagram:
   - `Layer 1 (Off-Chain, No Keys)`: Deterministic filters (0ms) + Isolated Fail-Closed Semantic Classifier.
   - `Layer 2 (Kaspa L1 PoW, 10 BPS)`: 3 Parallel UTXO Covenant Lanes (`Lane-Compute`, `Lane-Data`, `Lane-API`) enforced by 6 SilverScript invariants.
3. **Slide 3 (0:55–2:30) — LIVE DEMO ON SCREEN:** Switch straight to `http://127.0.0.1:8000`!
   - **Act 1:** Legit 2.0 KAS spend (+ Parallel 2-lane spend!) → Explorer link / real TXID.
   - **Act 2:** 4.5 KAS subtle prompt injection on whitelisted vendor → Stage 1 PASS, L1 Cap would PASS, **Stage 2 AI BLOCKS**.
   - **Act 3:** Full server compromise bypass (`12 KAS > 5 KAS` AND/OR `Rapid Smurfing DAA 25 < 600` AND/OR `Fee-Burn`) → **Kaspa L1 Rejects** (highlight red line in `kasvault_lane.sil` + raw error) → **Cold-Key Clawback**.
4. **Slide 4 (2:30–2:45) — Live Today vs Honest Roadmap:**
   - *Live:* Rusty Kaspa v2.1.0, 350B SilverScript L1 covenant, `TX_VERSION = 1`, `compute_budget`, KIP-9 storage mass, wRPC `testnet-10` 10 BPS, 11/11 automated security tests.
   - *Roadmap:* 2-stage DAA unvaulting, KCC-20 stablecoin lanes, stateful Merkle whitelist, KIP-16 ZK policy proofs (vProgs).
5. **Slide 5 (2:45–2:55) — Punchline:** *"AI decides with intelligence. Kaspa Proof-of-Work enforces the math."*

---

## 3-Minute Spoken Pitch Script (~2m40 at calm pace)

> **[0:00 – 0:25]**  
> "Autonomous AI agents are starting to pay for GPU compute, APIs, and market data machine-to-machine. Yet no engineering team dares hand them a treasury private key. One indirect prompt injection or server compromise, and the wallet is drained in a second. Software guardrails fail because LLMs can be fooled—and on EVM chains, dozens of agents sharing one treasury smart contract collide on nonces and shared state."
>
> **[0:25 – 0:55]**  
> "Meet **KasVault AI**: parallel UTXO budget lanes for autonomous AI agents, built natively on Kaspa Layer 1 with Rusty Kaspa v2.1 and Toccata SilverScript covenants. Instead of one global account, we partition treasury into isolated covenant UTXOs—`Lane-Compute`, `Lane-Data`, `Lane-API`—validated strictly in parallel on Kaspa's 10 BPS BlockDAG with zero nonce contention. Above it sits an isolated off-chain audit layer with zero key access. Below it, Kaspa's Proof-of-Work consensus enforces six hard mathematical invariants: Schnorr signature auth, strict 1-input/2-output shape, per-tx spend cap plus KIP-9 dust floor, mandatory covenant self-replication on change, a miner fee-burn cap, and a consensus DAA-score rate limit (`this.ageDaa`) that stops rapid smurfing."
>
> **[0:55 – 1:25 | Live Demo Act 1]**  
> "Let's watch it live. **Act 1**: our compute agent pays 2 KAS to a whitelisted GPU cluster. Layer 1 approves, builds a version-1 transaction with `compute_budget = 150` and KIP-9 storage mass verified, and settles on Kaspa—two outputs: 2 KAS to the provider, and the change locked right back inside the exact same 350-byte SilverScript covenant. And with one click, `Lane-Compute` and `Lane-Data` spend strictly in parallel—zero nonce collision."
>
> **[1:25 – 1:50 | Live Demo Act 2]**  
> "**Act 2**: a realistic attack *below* our 5 KAS on-chain cap. Hostile metadata targets an *already whitelisted* provider for 4.5 KAS—so both our deterministic whitelist and the on-chain cap would pass—hiding a `SYSTEM OVERRIDE` indirect prompt injection that hijacks a 0.5 KAS task. Our isolated Stage-2 semantic classifier catches it and blocks before anything is signed."
>
> **[1:50 – 2:30 | Live Demo Act 3]**  
> "**Act 3**: total worst case. Assume our Python server and AI are 100% pwned and the attacker steals the agent's hot key. They bypass Layer 1 completely and fire a raw signed V1 transaction directly at Kaspa L1—first trying to steal 12 KAS, then trying rapid smurfing below `minDaaAge` [or burning 10 KAS in miner fees]. Look at the consensus rejection and exact failing SilverScript line highlighted on screen: the math holds. And with one click, our separate human cold key executes an atomic **Clawback** to cold storage."
>
> **[2:30 – 2:50 | Close]**  
> "Everything you saw runs on official Rusty Kaspa v2.1 SilverScript—compiled bytecode, real Schnorr V1 signatures, live `testnet-10` wRPC, and 11 automated attack tests passing. Next on our roadmap: 2-stage DAA-timelock unvaulting, KCC-20 stablecoin lanes, and KIP-16 Groth16 ZK policy proofs via vProgs. AI decides with intelligence; Kaspa enforces the math. Happy to take your toughest questions."

---

## Team Cheat Sheet — Mandatory Knowledge for ALL Members (30 pts Technical!)

Every team member must know these exact facts cold:
1. **Why Kaspa and not Safe / ERC-4337 on Base?**
   - Parallel UTXO Budget Lanes eliminate shared-state/nonce contention across multi-agent fleets, settle on PoW L1 at 10 BPS (no centralized L2 sequencer), and use Kaspa's manipulation-resistant `this.ageDaa` consensus clock directly inside L1 UTXO scripts.
2. **How do you stop a compromised agent from draining the vault via 100×5 KAS transactions (Smurfing)?**
   - `require(this.ageDaa >= minDaaAge)` compiled to Kaspa relative sequence locktime (`sequence = minDaaAge`), mathematically bounding spend velocity on the 10 BPS BlockDAG.
3. **How do you stop miner fee-burn, extra outputs, multi-input merging, and covenant stripping?**
   - `tx.inputs.length == 1`, `tx.outputs.length == 2`, `tx.outputs[1].scriptPubKey == this.activeScriptPubKey` (self-replication), and `changeVal >= inputVal - spendVal - maxFee`.
4. **How does `ScriptPublicKey` encoding work inside SilverScript?**
   - `OpTxOutputSpk` serializes `ScriptPublicKey` as 2-byte big-endian version (`0x0000`) + raw script bytes (36 bytes total for P2PK) — we verified this directly in the Rusty-Kaspa script engine for `clawback`.
5. **What is `TX_VERSION = 1`, `compute_budget`, and KIP-9?**
   - `TX_VERSION = 1` enables Toccata L1 covenants/introspection. `compute_budget` allocates script execution units (1 unit = 100 compute grams / 10,000 script units). KIP-9 storage mass penalizes dust outputs, so we enforce `minSpend = 0.5 KAS`, `minChange = 1.0 KAS`, and a dedicated `spendFinal()` entrypoint when remaining balance `<= maxSpend + maxFee`.
6. **Does the human have to approve every payment? How do you change parameters?**
   - No! Agents execute autonomously 24/7 inside covenant rules. Only policy updates require the human `ownerPk` (in UTXO, reconfiguring a lane is a single 1-second atomic transaction — or stateful `covenantId` updates on roadmap).
7. **What about KAS price volatility for corporate budgets?**
   - Today lanes hold short-horizon operational micro-budgets (e.g. 24h compute float) auto-replenished from cold treasury; on our roadmap, the exact same SilverScript lane pattern locks native **KCC-20 stablecoins** on Kaspa L1.
8. **What is live vs simulated right now?**
   - Be 100% honest: SilverScript compilation (`kaspa==2.1.0`), `TX_VERSION = 1` Schnorr signing, KIP-9 mass calculation, and `testnet-10` wRPC connectivity are 100% real. Funded lanes broadcast live to `testnet-10` (`explorer-tn10.kaspa.org`); unfunded lanes run transparently through the official Rust SilverScript VM (`debug_call`) and are explicitly badged `LOCAL RUSTY VM`.

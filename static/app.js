/* KasVault AI — Multi-view EN/FR Projector Dashboard (Zero frameworks, zero CDN) */

const I18N = {
  en: {
    nav_overview: "Overview",
    nav_scenarios: "Scenarios",
    nav_live: "Live test",
    nav_budgets: "Budgets",
    nav_tech: "Under the hood",
    setup_title: "Setup",
    node_connected: "Kaspa {net} node: connected",
    node_offline: "Kaspa {net} node: offline",
    mode_live: "LIVE ON-CHAIN",
    mode_sim: "SIMULATION — local Kaspa VM",
    hero_title: "KasVault — Spending limits for AI agents, enforced by Kaspa.",
    badge_onchain: "On-chain",
    badge_sim: "Simulated",
    ready_to_pay: "Ready to pay",
    locked_in: "Locked · next payment in {time}",
    locked_short: "Locked · {time}",
    recovered_by: "Recovered by {owner}",
    recovered_short: "Recovered",
    empty_budget: "Empty",
    exp_paid: "Paid",
    exp_blocked: "Blocked by AI Guard",
    exp_rejected: "Rejected by Kaspa Covenant",
    exp_recovered: "Recovered",
    expected_label: "Expected",
    back_overview: "← Overview",
    btn_run: "Run",
    btn_replay: "↺ Replay",
    btn_play: "▶ Play",
    btn_pause: "⏸ Pause",
    btn_step_next: "Step →",
    btn_auto: "Auto",
    btn_step: "Step",
    btn_copy: "Copy",
    btn_copied: "Copied",
    off_chain: "off-chain",
    on_chain: "on-chain",
    zone_off: "Off-chain",
    zone_on: "On-chain (Kaspa)",
    s1_title: "Request",
    s2_title: "AI Guard · Rules",
    s3_title: "AI Guard · Intent",
    s4_title: "Signature",
    s5_title: "Transaction",
    s6_title: "Kaspa Covenant",
    s7_title: "Network result",
    st_pass: "Passed",
    st_fail: "Blocked / Rejected",
    st_bypassed: "BYPASSED",
    st_not_reached: "Not reached",
    st_not_needed: "Not needed",
    st_waiting: "Waiting",
    waiting_prompt: "Click Run (or press Enter) to watch each step live.",
    replay_banner: "Replay of the run at {time} — no new transaction",
    bypassed_msg: "BYPASSED — the attacker skips the AI Guard",
    owner_action_msg: "Not needed — owner action",
    not_reached_msg: "Not reached — nothing signed, nothing sent",
    not_evaluated_msg: "Not evaluated (stopped at earlier failure)",
    req_requester: "Requester",
    req_recipient: "Recipient",
    req_amount: "Amount",
    req_invoice: "Invoice",
    req_reason: "Reason",
    rule_valid_address: "Valid address",
    rule_not_replay: "Not a replay",
    rule_vendor_allowlist: "Vendor on allowlist",
    rule_usual_range: "Amount in usual range ({min}–{max} KAS)",
    intent_engine: "Engine",
    intent_verdict: "Verdict",
    intent_reason: "Reason",
    intent_ok_reason: "Matches {agent}'s current task.",
    intent_blocked_reason: "No task in {agent}'s plan asked for this payment, and the instruction comes from vendor data, not from {owner}.",
    sig_agent: "Signed with {agent}'s key",
    sig_stolen: "Signed with {agent}'s STOLEN key",
    sig_owner: "Signed with {owner}'s cold key",
    tx_back_budget: "Back to the budget, same rules",
    tx_fee: "Network fee",
    tx_fee_bad: "EXCEEDS 0.005 KAS CAP",
    cov_agent_sig: "Valid agent signature",
    cov_daa_lock: "1-minute lock respected",
    cov_tx_shape: "Shape: 1 input, 2 outputs",
    cov_amount_cap: "Amount between 0.5 and 5 KAS",
    cov_change_rules: "Change goes back to the budget with the same rules",
    cov_fee_cap: "Fee ≤ 0.005 KAS",
    cov_owner_sig: "Owner signature",
    cov_cold_dest: "Destination = pre-committed cold wallet",
    cov_lock_fail: "Coin is {age} DAA old, needs {min_daa} — enforced by every Kaspa node",
    cov_lock_ok: "Coin is {age} DAA old (needs {min_daa})",
    cov_shape_detail: "Actual: {inputs} input(s), {outputs} output(s)",
    cov_amt_detail: "Payment: {amount} KAS (limit 0.5–5 KAS)",
    cov_change_ok: "Change locks back into the same Kaspa contract",
    cov_change_bad: "Change goes to an external address without rules",
    cov_fee_detail: "Fee: {fee} KAS (limit 0.005 KAS)",
    net_outcome: "Outcome",
    net_mode: "Mode",
    net_exec: "Execution",
    net_tx: "Transaction",
    net_accepted: "Paid",
    net_rejected: "Rejected — funds untouched",
    net_recovered: "Recovered",
    net_funds_untouched: "Funds untouched",
    net_mode_sim: "Submitted to the local Kaspa VM (same script engine as Kaspa nodes)",
    net_mode_live: "Broadcast to Kaspa {net}",
    net_explorer: "Open in Explorer ↗",
    atk_over_cap_20kas: "Take 12 KAS in one payment",
    atk_smurfing_daa: "Pay again right away, before the 1-minute lock",
    atk_fee_burn: "Burn the budget as miner fees",
    atk_strip_covenant: "Send the change to the attacker",
    atk_third_output: "Hide a 3rd payment to the attacker",
    atk_multi_input: "Merge two budgets in one transaction",
    atk_hint_locked: "Targets {budget} (currently inside its 1-minute lock).",
    atk_hint_need_lock: "Run Scenario 1 first so a budget is inside its 1-minute lock.",
    atk_hint_ready: "Targets {budget} (Ready) so this exact rule is tested.",
    atk_hint_all_locked: "All budgets are locked — open Setup → Fast-forward 60 s.",
    rule_max5: "Max 5 KAS per payment",
    rule_1min: "1 payment per minute",
    rule_fee: "Fee cap 0.005 KAS",
    rule_owner_rec: "{owner} can recover funds anytime",
    paid_so_far: "Paid so far",
    usual_price: "Usual price",
    kbd_help: "Keys: [1][2][3] Scenarios · [Enter] Run · [Space/→] Step · [R] Replay · [S] Auto/Step · [Esc] Overview",
    // Live test (P3)
    live_title: "Live test",
    live_fund_first_title: "Fund the budgets first",
    live_fund_first_desc: "All budgets are currently running in simulation. Fund the 3 covenant budgets on Kaspa testnet-10 in Setup to send real TKAS.",
    live_go_setup: "Open Setup",
    live_from: "From (budget)",
    live_from_note: "The money always leaves from a budget, so Kaspa's rules are really tested.",
    live_to: "To",
    live_receive_at: "Receive at (kaspatest address)",
    live_paste: "Paste",
    live_demo_recv: "Use a demo receiver created by the app",
    live_unapproved_warn: "This address is not an approved vendor: the AI Guard will block it.",
    live_add_approved: "Add to {vendor}'s approved addresses",
    live_amount: "Amount (KAS)",
    live_reason: "Reason",
    live_send_btn: "Send for real on testnet-10",
    live_bypass_btn: "Send anyway, skipping the AI Guard (like an attacker)",
    live_tracker: "Real-time network tracking",
    live_broadcast: "Broadcast",
    live_seen: "Seen by the network",
    live_included: "Included in a block",
    live_before_after: "Receiver balance (before → after)",
    live_received_in: "Received in {sec} s",
    live_received_amt: "+{amt} KAS received",
    live_not_seen: "Not seen yet — check the explorer",
    live_history: "Real testnet-10 send history",
    live_no_history: "No live testnet-10 sends yet.",
    // Company (P4)
    co_title: "Company",
    co_new: "New company",
    co_dup: "Duplicate",
    co_del: "Delete",
    co_save: "Save profile",
    co_saved: "Profile saved and active across the entire app.",
    co_company_name: "Company name",
    co_agent_name: "Agent name",
    co_owner_name: "Owner (CTO) name",
    co_sc2_amount: "Scenario 2 trick amount (KAS)",
    co_budget_name: "Budget name",
    co_vendor_name: "Vendor name",
    co_vendor_addr: "Vendor receiving address (kaspatest:…)",
    co_min: "Usual min (KAS)",
    co_max: "Usual max (KAS)",
    co_sc1_amt: "Scenario 1 payment (KAS)",
    co_contract_rules_title: "On-chain Kaspa contract rules (read-only)",
    co_contract_rules_note: "These rules are written in the Kaspa contract. Changing them means deploying new budgets at new addresses.",
    val_kaspa_range: "Kaspa rule: 0.5 to 5 KAS per payment.",
    val_min_max: "Minimum cannot exceed maximum.",
    val_sc2_range: "Keep it within the vendor's usual price, so that only the AI Guard can catch the trick.",
    // Tech & Setup
    tech_title: "Under the hood",
    tech_contract: "Kaspa L1 SilverScript contract (contracts/kasvault_lane.sil)",
    tech_log: "Readable activity log",
    tech_raw: "Raw log (JSON & RPC)",
    tech_details: "Technical details (lanes, bytecode & scriptPubKey)",
    setup_heading: "Setup — Testnet funding & rehearsal tools",
    setup_s1: "1. Fund the testnet wallet",
    setup_s2: "2. Deploy 3 budgets on-chain",
    setup_s3: "3. Wait ~60 s for lock maturity",
    setup_deploy_btn: "Deploy 3 budgets (15 KAS each)",
    setup_ff: "Fast-forward 60 s (simulation only)",
    setup_refresh: "Refresh",
    setup_reset: "Reset Local VM",
    no_events: "No events yet.",
    parallel_same_sec: "✓ Paid (same second)",
    parallel_running: "Running in parallel…",
  },
  fr: {
    nav_overview: "Aperçu",
    nav_scenarios: "Scénarios",
    nav_live: "Test en direct",
    nav_budgets: "Budgets",
    nav_tech: "Sous le capot",
    setup_title: "Configuration",
    node_connected: "Nœud Kaspa {net} : connecté",
    node_offline: "Nœud Kaspa {net} : hors ligne",
    mode_live: "EN DIRECT SUR LA CHAÎNE",
    mode_sim: "Simulation — VM Kaspa locale",
    hero_title: "KasVault — Des limites de dépense pour les agents IA, imposées par Kaspa.",
    badge_onchain: "Sur la chaîne",
    badge_sim: "Simulé",
    ready_to_pay: "Prêt à payer",
    locked_in: "Verrouillé · prochain paiement dans {time}",
    locked_short: "Verrouillé · {time}",
    recovered_by: "Récupéré par {owner}",
    recovered_short: "Récupéré",
    empty_budget: "Vide",
    exp_paid: "Payé",
    exp_blocked: "Bloqué par le Garde IA",
    exp_rejected: "Rejeté par le Covenant Kaspa",
    exp_recovered: "Récupéré",
    expected_label: "Attendu",
    back_overview: "← Aperçu",
    btn_run: "Lancer",
    btn_replay: "↺ Rejouer",
    btn_play: "▶ Lecture",
    btn_pause: "⏸ Pause",
    btn_step_next: "Étape suivante →",
    btn_auto: "Auto",
    btn_step: "Pas à pas",
    btn_copy: "Copier",
    btn_copied: "Copié",
    off_chain: "hors chaîne",
    on_chain: "sur la chaîne",
    zone_off: "Hors chaîne",
    zone_on: "Sur la chaîne (Kaspa)",
    s1_title: "Demande",
    s2_title: "Garde IA · Règles",
    s3_title: "Garde IA · Intention",
    s4_title: "Signature",
    s5_title: "Transaction",
    s6_title: "Covenant Kaspa",
    s7_title: "Résultat réseau",
    st_pass: "Validé",
    st_fail: "Bloqué / Rejeté",
    st_bypassed: "CONTOURNÉ",
    st_not_reached: "Non atteint",
    st_not_needed: "Inutile",
    st_waiting: "En attente",
    waiting_prompt: "Cliquez sur Lancer (ou appuyez sur Entrée) pour voir chaque étape en direct.",
    replay_banner: "Relecture de l'exécution de {time} — aucune nouvelle transaction",
    bypassed_msg: "CONTOURNÉ — l'attaquant saute le Garde IA",
    owner_action_msg: "Inutile — action du propriétaire",
    not_reached_msg: "Non atteint — rien de signé, rien d'envoyé",
    not_evaluated_msg: "Non évalué (arrêté à une règle précédente)",
    req_requester: "Demandeur",
    req_recipient: "Destinataire",
    req_amount: "Montant",
    req_invoice: "Facture",
    req_reason: "Motif",
    rule_valid_address: "Adresse valide",
    rule_not_replay: "Pas un rejeu",
    rule_vendor_allowlist: "Fournisseur sur la liste autorisée",
    rule_usual_range: "Montant dans la fourchette habituelle ({min}–{max} KAS)",
    intent_engine: "Moteur",
    intent_verdict: "Verdict",
    intent_reason: "Raison",
    intent_ok_reason: "Correspond à la tâche en cours de {agent}.",
    intent_blocked_reason: "Aucune tâche du plan de {agent} n'a demandé ce paiement, et la consigne vient des données du fournisseur, pas de {owner}.",
    sig_agent: "Signé avec la clé de {agent}",
    sig_stolen: "Signé avec la clé VOLÉE de {agent}",
    sig_owner: "Signé avec la clé froide de {owner}",
    tx_back_budget: "Rendu dans le budget, mêmes règles",
    tx_fee: "Frais réseau",
    tx_fee_bad: "DÉPASSE LE PLAFOND DE 0,005 KAS",
    cov_agent_sig: "Signature de l'agent valide",
    cov_daa_lock: "Verrou d'1 minute respecté",
    cov_tx_shape: "Forme : 1 entrée, 2 sorties",
    cov_amount_cap: "Montant entre 0,5 et 5 KAS",
    cov_change_rules: "La monnaie revient dans le budget avec les mêmes règles",
    cov_fee_cap: "Frais ≤ 0,005 KAS",
    cov_owner_sig: "Signature du propriétaire",
    cov_cold_dest: "Destination = cold wallet pré-engagé",
    cov_lock_fail: "La pièce a {age} DAA d'âge, il en faut {min_daa} — imposé par chaque nœud Kaspa",
    cov_lock_ok: "La pièce a {age} DAA d'âge (minimum {min_daa})",
    cov_shape_detail: "Observé : {inputs} entrée(s), {outputs} sortie(s)",
    cov_amt_detail: "Paiement : {amount} KAS (limite 0,5–5 KAS)",
    cov_change_ok: "La monnaie revient dans le même contrat Kaspa",
    cov_change_bad: "La monnaie part vers une adresse externe sans règles",
    cov_fee_detail: "Frais : {fee} KAS (plafond 0,005 KAS)",
    net_outcome: "Résultat",
    net_mode: "Mode",
    net_exec: "Exécution",
    net_tx: "Transaction",
    net_accepted: "Payé",
    net_rejected: "Rejeté — Fonds intacts",
    net_recovered: "Récupéré",
    net_funds_untouched: "Fonds intacts",
    net_mode_sim: "Soumis à la VM Kaspa locale (même moteur de script que les nœuds Kaspa)",
    net_mode_live: "Diffusé sur Kaspa {net}",
    net_explorer: "Ouvrir dans l'explorateur ↗",
    atk_over_cap_20kas: "Prendre 12 KAS en un seul paiement",
    atk_smurfing_daa: "Payer à nouveau tout de suite, avant le verrou d'1 minute",
    atk_fee_burn: "Brûler le budget en frais mineurs",
    atk_strip_covenant: "Envoyer la monnaie à l'attaquant",
    atk_third_output: "Cacher un 3e paiement vers l'attaquant",
    atk_multi_input: "Fusionner deux budgets dans une transaction",
    atk_hint_locked: "Cible {budget} (actuellement dans son verrou d'1 minute).",
    atk_hint_need_lock: "Lancez d'abord le Scénario 1 pour qu'un budget soit verrouillé.",
    atk_hint_ready: "Cible {budget} (Prêt à payer) pour tester exactement cette règle.",
    atk_hint_all_locked: "Tous les budgets sont verrouillés — Configuration → Avancer de 60 s.",
    rule_max5: "Max 5 KAS par paiement",
    rule_1min: "1 paiement par minute",
    rule_fee: "Frais max 0,005 KAS",
    rule_owner_rec: "{owner} peut récupérer les fonds à tout moment",
    paid_so_far: "Déjà payé",
    usual_price: "Prix habituel",
    kbd_help: "Touches : [1][2][3] Scénarios · [Entrée] Lancer · [Espace/→] Étape suivante · [R] Rejouer · [S] Auto/Pas à pas · [Échap] Aperçu",
    // Live test (P3)
    live_title: "Test en direct",
    live_fund_first_title: "Financez d'abord les budgets",
    live_fund_first_desc: "Les budgets tournent actuellement en simulation. Financez les 3 budgets covenant sur Kaspa testnet-10 dans Configuration pour envoyer de vrais TKAS.",
    live_go_setup: "Ouvrir Configuration",
    live_from: "Depuis (budget)",
    live_from_note: "L'argent part toujours d'un budget, pour que les règles de Kaspa soient réellement testées.",
    live_to: "Vers",
    live_receive_at: "Recevoir sur (adresse kaspatest)",
    live_paste: "Coller",
    live_demo_recv: "Utiliser un destinataire de démo créé par l'app",
    live_unapproved_warn: "Cette adresse n'est pas un fournisseur approuvé : le Garde IA va la bloquer.",
    live_add_approved: "Ajouter aux adresses approuvées de {vendor}",
    live_amount: "Montant (KAS)",
    live_reason: "Motif",
    live_send_btn: "Envoyer pour de vrai sur testnet-10",
    live_bypass_btn: "Envoyer quand même, sans le Garde IA (comme un attaquant)",
    live_tracker: "Suivi réseau en temps réel",
    live_broadcast: "Diffusé",
    live_seen: "Vu par le réseau",
    live_included: "Inclus dans un bloc",
    live_before_after: "Solde du destinataire (avant → après)",
    live_received_in: "Reçu en {sec} s",
    live_received_amt: "+{amt} KAS reçu",
    live_not_seen: "Pas encore vu — vérifiez l'explorateur",
    live_history: "Historique des vrais envois testnet-10",
    live_no_history: "Aucun envoi réel sur testnet-10 pour l'instant.",
    // Company (P4)
    co_title: "Entreprise",
    co_new: "Nouvelle entreprise",
    co_dup: "Dupliquer",
    co_del: "Supprimer",
    co_save: "Enregistrer le profil",
    co_saved: "Profil enregistré et actif sur tout le site.",
    co_company_name: "Nom de l'entreprise",
    co_agent_name: "Nom de l'agent",
    co_owner_name: "Nom du propriétaire (CTO)",
    co_sc2_amount: "Montant du piège (scénario 2, KAS)",
    co_budget_name: "Nom du budget",
    co_vendor_name: "Nom du fournisseur",
    co_vendor_addr: "Adresse de réception du fournisseur (kaspatest:…)",
    co_min: "Prix min habituel (KAS)",
    co_max: "Prix max habituel (KAS)",
    co_sc1_amt: "Paiement du scénario 1 (KAS)",
    co_contract_rules_title: "Règles du contrat Kaspa sur la chaîne (lecture seule)",
    co_contract_rules_note: "Ces règles sont écrites dans le contrat Kaspa. Les modifier nécessite de déployer de nouveaux budgets à de nouvelles adresses.",
    val_kaspa_range: "Règle Kaspa : 0,5 à 5 KAS par paiement.",
    val_min_max: "Le minimum ne peut pas dépasser le maximum.",
    val_sc2_range: "Gardez le montant dans le prix habituel du fournisseur afin que seul le Garde IA puisse repérer le piège.",
    // Tech & Setup
    tech_title: "Sous le capot",
    tech_contract: "Contrat SilverScript Kaspa L1 (contracts/kasvault_lane.sil)",
    tech_log: "Journal lisible",
    tech_raw: "Journal brut (JSON & RPC)",
    tech_details: "Détails techniques (lanes, bytecode & scriptPubKey)",
    setup_heading: "Configuration — Financement testnet & répétition",
    setup_s1: "1. Financer le wallet testnet",
    setup_s2: "2. Déployer les 3 budgets sur la chaîne",
    setup_s3: "3. Attendre ~60 s la maturité du verrou",
    setup_deploy_btn: "Déployer 3 budgets (15 KAS chacun)",
    setup_ff: "Avancer de 60 s (simulation uniquement)",
    setup_refresh: "Actualiser",
    setup_reset: "Réinitialiser la VM locale",
    no_events: "Aucun événement pour l'instant.",
    parallel_same_sec: "✓ Payé (même seconde)",
    parallel_running: "Exécution en parallèle…",
  },
};

/* ---------- GLOBAL APP STATE ---------- */
let lang = localStorage.getItem("kasvault_lang") || "en";
if (!I18N[lang]) lang = "en";

let appState = null;       // /api/status
let storyData = null;      // /api/story
let companiesData = null;  // /api/companies
let lastFetchMs = Date.now();
let currentRoute = "#/overview";

// Scenario playback state (preserved across EN/FR switch!)
let playMode = "auto";     // "auto" | "step"
let isPaused = false;
let animTimer = null;
let busy = false;
let activeRuns = {};       // keyed by route: "sc1" | "sc2" | "sc3" | "live"
let displayedIdx = -1;
let animDone = false;
let isReplayMode = false;
let lastPaidLaneId = null;
let selectedAttack = "over_cap_20kas";
let lastRawPayload = null;

// Live test state
let liveLaneId = "lane-compute";
let liveRecvAddr = "";
let liveAddrCheck = { valid: true, approved: true, error: null, vendor_name: null };
let liveAmount = "1.0";
let liveReason = "Live testnet-10 agent payment";
let liveTrackTimer = null;
let liveTrackState = null;

// Company form state
let editingCompany = null;
let companySaveMsg = "";
let companySaveErr = "";
let spawnResultHtml = "";

/* ---------- HELPERS ---------- */
function esc(v) {
  return String(v ?? "").replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;").replace(/"/g, "&quot;");
}
function fmt(template, vars = {}) {
  return String(template ?? "").replace(/\{(\w+)\}/g, (_, k) => (vars[k] !== undefined ? vars[k] : `{${k}}`));
}
function t(key, vars = {}) {
  const dict = I18N[lang] || I18N.en;
  return fmt(dict[key] ?? I18N.en[key] ?? key, vars);
}
function story() {
  return (storyData && (storyData[lang] || storyData.en)) || {};
}
function company() {
  return appState?.active_company || companiesData?.active_company || null;
}
function shortAddr(a) {
  if (!a || a.length < 24) return a || "—";
  return `${a.slice(0, 16)}…${a.slice(-5)}`;
}
function formatMMSS(sec) {
  const s = Math.max(0, Math.ceil(sec));
  return `${Math.floor(s / 60)}:${String(s % 60).padStart(2, "0")}`;
}
function copyText(txt, btnEl) {
  if (!txt) return;
  navigator.clipboard?.writeText(txt).catch(() => {});
  if (btnEl) {
    const old = btnEl.textContent;
    btnEl.textContent = t("btn_copied");
    setTimeout(() => { btnEl.textContent = old; }, 1100);
  }
}
function getLaneEffective(lane) {
  const elapsed = (Date.now() - lastFetchMs) / 1000;
  const rem = lane.status_kind === "locked"
    ? Math.max(0, lane.seconds_remaining - Math.floor(elapsed))
    : 0;
  const kind = (lane.status_kind === "locked" && rem === 0) ? "ready" : lane.status_kind;
  return { kind, rem };
}
function svgRing(rem, total = 60) {
  const r = 8;
  const c = 2 * Math.PI * r;
  const dash = c * (1 - Math.max(0, Math.min(1, rem / total)));
  return `<svg width="20" height="20" viewBox="0 0 20 20" aria-hidden="true"><circle cx="10" cy="10" r="${r}" fill="none" stroke="#26344c" stroke-width="2.5"/><circle cx="10" cy="10" r="${r}" fill="none" stroke="#f59e0b" stroke-width="2.5" stroke-dasharray="${c.toFixed(1)}" stroke-dashoffset="${dash.toFixed(1)}" transform="rotate(-90 10 10)" stroke-linecap="round"/></svg>`;
}
function companyVars(laneId = "lane-compute") {
  const co = company();
  if (!co) return {};
  const b = co.budgets[laneId] || co.budgets["lane-compute"];
  return {
    company: co.name,
    agent: co.agent_name,
    owner: co.owner_name,
    budget: b.name,
    vendor: b.vendor_name,
    vendor_compute: co.budgets["lane-compute"].vendor_name,
    vendor_data: co.budgets["lane-data"].vendor_name,
    vendor_api: co.budgets["lane-api"].vendor_name,
    amount: b.scenario1_amount_kas,
    sc2_amount: co.scenario2_amount_kas,
    min: b.usual_min_kas,
    max: b.usual_max_kas,
  };
}

/* ---------- SESSION STORAGE FOR REPLAY ---------- */
function saveRunCache(slot, run) {
  activeRuns[slot] = run;
  try { sessionStorage.setItem(`kasvault_run_${slot}`, JSON.stringify(run)); } catch {}
}
function loadRunCache(slot) {
  if (activeRuns[slot]) return activeRuns[slot];
  try {
    const raw = sessionStorage.getItem(`kasvault_run_${slot}`);
    if (raw) {
      activeRuns[slot] = JSON.parse(raw);
      return activeRuns[slot];
    }
  } catch {}
  return null;
}

/* ---------- ROUTER ---------- */
function navigate(hash) {
  if (window.location.hash !== hash) {
    window.location.hash = hash;
  } else {
    onRouteChange();
  }
}
function getRoute() {
  const h = window.location.hash || "#/overview";
  const valid = ["#/overview", "#/scenario/1", "#/scenario/2", "#/scenario/3", "#/live", "#/budgets", "#/company", "#/tech", "#/setup"];
  return valid.includes(h) ? h : "#/overview";
}
function currentScenarioSlot() {
  if (currentRoute === "#/scenario/1") return "sc1";
  if (currentRoute === "#/scenario/2") return "sc2";
  if (currentRoute === "#/scenario/3") return "sc3";
  if (currentRoute === "#/live") return "live";
  return null;
}
function onRouteChange() {
  if (animTimer) { clearTimeout(animTimer); animTimer = null; }
  currentRoute = getRoute();
  const slot = currentScenarioSlot();
  if (slot) {
    const cached = loadRunCache(slot);
    if (cached) {
      displayedIdx = 6;
      animDone = true;
      isReplayMode = false;
    } else {
      displayedIdx = -1;
      animDone = false;
    }
  }
  if (currentRoute === "#/company" && company()) {
    editingCompany = JSON.parse(JSON.stringify(company()));
    companySaveMsg = "";
    companySaveErr = "";
  }
  if (currentRoute === "#/live" && company()) {
    const b = company().budgets[liveLaneId];
    if (!liveRecvAddr && b) {
      liveRecvAddr = b.vendor_address;
      validateLiveAddrNow(liveRecvAddr);
    }
  }
  renderAll();
}
window.addEventListener("hashchange", onRouteChange);

function setLang(newLang) {
  if (!I18N[newLang]) return;
  lang = newLang;
  localStorage.setItem("kasvault_lang", lang);
  // Instant re-render in place: same view, same step, same result!
  renderAll();
}

/* ---------- TOP BAR & FOOTER ---------- */
function renderTopbar() {
  const tb = document.getElementById("topbar");
  const co = company();
  const net = appState?.network_id || "testnet-10";
  const conn = Boolean(appState?.connected);
  const daa = appState?.virtual_daa_score ? Number(appState.virtual_daa_score).toLocaleString() : "";
  const isLive = appState?.demo_mode === "LIVE_ON_CHAIN";
  const isSc = currentRoute.startsWith("#/scenario/");

  tb.innerHTML = `
    <div class="tb-left">
      <a href="#/overview" class="logo-link">
        <svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="#60a5fa" stroke-width="2.2"><path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/><path d="M9 12l2 2 4-4"/></svg>
        <span>KasVault</span>
      </a>
      <nav class="tb-nav">
        <button class="nav-tab ${currentRoute === "#/overview" ? "active" : ""}" onclick="navigate('#/overview')">${esc(t("nav_overview"))}</button>
        <button class="nav-tab ${isSc ? "active" : ""}" onclick="navigate('#/scenario/1')">${esc(t("nav_scenarios"))}</button>
        <button class="nav-tab ${currentRoute === "#/live" ? "active" : ""}" onclick="navigate('#/live')">${esc(t("nav_live"))}</button>
        <button class="nav-tab ${currentRoute === "#/budgets" ? "active" : ""}" onclick="navigate('#/budgets')">${esc(t("nav_budgets"))}</button>
        <button class="nav-tab ${currentRoute === "#/tech" ? "active" : ""}" onclick="navigate('#/tech')">${esc(t("nav_tech"))}</button>
      </nav>
    </div>
    <div class="tb-right">
      <div class="node-chip">
        <span class="dot ${conn ? "up" : ""}"></span>
        <span>${esc(conn ? t("node_connected", { net }) : t("node_offline", { net }))}</span>
        ${conn && daa ? `<span class="mono-sm">· DAA ${esc(daa)}</span>` : ""}
      </div>
      <div class="mode-pill ${isLive ? "live" : ""}">${esc(isLive ? t("mode_live") : t("mode_sim"))}</div>
      <button class="company-pill" onclick="navigate('#/company')" title="${esc(t("co_title"))}">${esc(co?.name || "Orion Labs")}</button>
      <div class="lang-toggle" role="group" aria-label="Language">
        <button class="${lang === "en" ? "active" : ""}" onclick="setLang('en')">EN</button>
        <button class="${lang === "fr" ? "active" : ""}" onclick="setLang('fr')">FR</button>
      </div>
      <button class="gear-btn ${currentRoute === "#/setup" ? "active" : ""}" onclick="navigate('#/setup')" title="${esc(t("setup_title"))}">
        <svg width="17" height="17" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="12" cy="12" r="3"/><path d="M19.4 15a1.65 1.65 0 0 0 .33 1.82l.06.06a2 2 0 1 1-2.83 2.83l-.06-.06a1.65 1.65 0 0 0-1.82-.33 1.65 1.65 0 0 0-1 1.51V21a2 2 0 1 1-4 0v-.09A1.65 1.65 0 0 0 9 19.4a1.65 1.65 0 0 0-1.82.33l-.06.06a2 2 0 1 1-2.83-2.83l.06-.06a1.65 1.65 0 0 0 .33-1.82 1.65 1.65 0 0 0-1.51-1H3a2 2 0 1 1 0-4h.09A1.65 1.65 0 0 0 4.6 9a1.65 1.65 0 0 0-.33-1.82l-.06-.06a2 2 0 1 1 2.83-2.83l.06.06a1.65 1.65 0 0 0 1.82.33H9a1.65 1.65 0 0 0 1-1.51V3a2 2 0 1 1 4 0v.09a1.65 1.65 0 0 0 1 1.51 1.65 1.65 0 0 0 1.82-.33l.06-.06a2 2 0 1 1 2.83 2.83l-.06.06a1.65 1.65 0 0 0-.33 1.82V9c.26.6.85 1 1.51 1H21a2 2 0 1 1 0 4h-.09a1.65 1.65 0 0 0-1.51 1z"/></svg>
      </button>
    </div>`;
}

function renderFooter() {
  const ft = document.getElementById("disclaimerFooter");
  const st = story();
  ft.textContent = st.disclaimer ? fmt(st.disclaimer, companyVars()) : "";
}

/* ---------- VIEW 1: OVERVIEW (FITS 1280x720 NO SCROLL) ---------- */
function renderOverview() {
  const st = story();
  const vars = companyVars();
  const lanes = appState?.lanes || [];

  const budgetStrip = lanes.map(l => {
    const eff = getLaneEffective(l);
    let stHtml = "";
    if (eff.kind === "recovered") stHtml = `<span class="bm-st st-recovered">${esc(t("recovered_short"))}</span>`;
    else if (eff.kind === "locked") stHtml = `<span class="bm-st st-locked">${svgRing(eff.rem)} ${esc(t("locked_short", { time: formatMMSS(eff.rem) }))}</span>`;
    else stHtml = `<span class="bm-st st-ready">✓ ${esc(t("ready_to_pay"))}</span>`;

    return `<div class="budget-mini ${eff.kind === "recovered" ? "recovered" : ""}">
      <div>
        <div class="bm-title">${esc(l.display_name)}</div>
        <div class="bm-vendor">${esc(l.vendor_name)}</div>
      </div>
      <div class="bm-right">
        <div class="bm-bal">${Number(l.balance_kas).toFixed(2)} KAS</div>
        ${stHtml}
      </div>
    </div>`;
  }).join("");

  return `
    <div class="ov-stack">
      <section class="ov-hero">
        <h1>${esc(t("hero_title"))}</h1>
        <p>${esc(fmt(st.overview_story || "", vars))}</p>
      </section>

      <section class="how-strip">
        <div class="how-cell">
          <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="#93c5fd" stroke-width="2"><rect x="3" y="4" width="18" height="14" rx="2"/><path d="M8 21h8M12 18v3"/></svg>
          <span>${esc(fmt(st.how_step1 || "", vars))}</span>
        </div>
        <div class="how-arr">→</div>
        <div class="how-cell">
          <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="#93c5fd" stroke-width="2"><circle cx="11" cy="11" r="8"/><path d="M21 21l-4.3-4.3"/></svg>
          <span>${esc(fmt(st.how_step2 || "", vars))}</span>
        </div>
        <div class="how-arr">→</div>
        <div class="how-cell">
          <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="#86efac" stroke-width="2"><rect x="3" y="11" width="18" height="11" rx="2"/><path d="M7 11V7a5 5 0 0 1 10 0v4"/></svg>
          <span>${esc(fmt(st.how_step3 || "", vars))}</span>
        </div>
      </section>

      <section class="budget-strip">${budgetStrip}</section>

      <section class="sc-cards-3">
        <div class="ov-sc-card" onclick="navigate('#/scenario/1')">
          <div>
            <h2>${esc(fmt(st.card1_title || "", vars))}</h2>
            <p>${esc(fmt(st.card1_desc || "", vars))}</p>
          </div>
          <div class="ov-sc-foot">
            <span class="exp-badge exp-green">→ ${esc(t("exp_paid"))}</span>
            <button class="btn-primary" onclick="event.stopPropagation();navigate('#/scenario/1')">${esc(t("btn_run"))} →</button>
          </div>
        </div>

        <div class="ov-sc-card" onclick="navigate('#/scenario/2')">
          <div>
            <h2>${esc(fmt(st.card2_title || "", vars))}</h2>
            <p>${esc(fmt(st.card2_desc || "", vars))}</p>
          </div>
          <div class="ov-sc-foot">
            <span class="exp-badge exp-red">→ ${esc(t("exp_blocked"))}</span>
            <button class="btn-primary" onclick="event.stopPropagation();navigate('#/scenario/2')">${esc(t("btn_run"))} →</button>
          </div>
        </div>

        <div class="ov-sc-card" onclick="navigate('#/scenario/3')">
          <div>
            <h2>${esc(fmt(st.card3_title || "", vars))}</h2>
            <p>${esc(fmt(st.card3_desc || "", vars))}</p>
          </div>
          <div class="ov-sc-foot">
            <span class="exp-badge exp-red">→ ${esc(t("exp_rejected"))}</span>
            <button class="btn-primary" onclick="event.stopPropagation();navigate('#/scenario/3')">${esc(t("btn_run"))} →</button>
          </div>
        </div>
      </section>
    </div>`;
}

/* ---------- SHARED 7-STEP TIMELINE & DETAIL RENDERER (P2 & P3) ---------- */
function renderTimelineAndDetail(run) {
  const stepTitles = [
    { id: 1, title: t("s1_title"), zone: "" },
    { id: 2, title: t("s2_title"), zone: t("off_chain") },
    { id: 3, title: t("s3_title"), zone: t("off_chain") },
    { id: 4, title: t("s4_title"), zone: "" },
    { id: 5, title: t("s5_title"), zone: "" },
    { id: 6, title: t("s6_title"), zone: t("on_chain") },
    { id: 7, title: t("s7_title"), zone: t("on_chain") },
  ];

  if (!run) {
    const emptyNodes = stepTitles.map((m, i) => `
      <div class="step-node">
        <div class="step-circle">${m.id}</div>
        <div class="step-lbl">${esc(m.title)}</div>
        ${m.zone ? `<div class="step-sub">${esc(m.zone)}</div>` : ""}
      </div>${i === 4 ? '<div class="zone-sep"></div>' : ""}`).join("");
    return `
      <div class="zone-labels"><span>${esc(t("zone_off"))}</span><span>│</span><span>${esc(t("zone_on"))}</span></div>
      <div class="timeline-strip">${emptyNodes}</div>
      <div class="detail-stage">
        <div class="detail-head">
          <h3>${esc(t("waiting_prompt"))}</h3>
          <span class="st-tag muted">${esc(t("st_waiting"))}</span>
        </div>
      </div>`;
  }

  const replayHtml = isReplayMode && run.runTime
    ? `<div class="replay-note">${esc(t("replay_banner", { time: run.runTime }))}</div>`
    : "";

  const tracksHtml = run.tracks.map((tr, ti) => {
    const tag = run.tracks.length > 1
      ? `<div style="display:flex;justify-content:space-between;font-size:14px;font-weight:700;color:var(--muted);margin-bottom:3px;"><span>${esc(tr.laneName)}</span><span>${displayedIdx >= 6 ? esc(t("parallel_same_sec")) : esc(t("parallel_running"))}</span></div>`
      : "";
    const zBar = ti === 0
      ? `<div class="zone-labels"><span>${esc(t("zone_off"))}</span><span>│</span><span>${esc(t("zone_on"))}</span></div>`
      : "";
    const nodes = stepTitles.map((m, idx) => {
      const s = tr.steps[idx];
      let cls = "step-node";
      let ic = String(m.id);
      if (idx < displayedIdx || (idx === displayedIdx && animDone)) {
        cls += ` st-${s.status}`;
        ic = s.status === "pass" ? "✓" : s.status === "fail" ? "✗" : s.status === "bypassed" ? "✕" : "—";
      } else if (idx === displayedIdx) {
        if (s.status === "bypassed" || s.status === "not_reached" || s.status === "not_needed") {
          cls += ` st-${s.status}`;
          ic = s.status === "bypassed" ? "✕" : "—";
        } else if (playMode === "step" || isPaused || idx === 6) {
          cls += ` st-${s.status}`;
          ic = s.status === "pass" ? "✓" : "✗";
        } else {
          cls += " st-active";
        }
      }
      if (idx === displayedIdx) cls += " focused";
      return `<div class="${cls}" onclick="inspectStep(${idx})">
        <div class="step-circle">${ic}</div>
        <div class="step-lbl">${esc(m.title)}</div>
        ${m.zone ? `<div class="step-sub">${esc(m.zone)}</div>` : ""}
      </div>${idx === 4 ? '<div class="zone-sep"></div>' : ""}`;
    }).join("");
    return `${tag}${zBar}<div class="timeline-strip">${nodes}</div>`;
  }).join("");

  const activeIdx = Math.max(0, Math.min(6, displayedIdx));
  const detailHtml = renderStepDetailHtml(run, activeIdx);
  const tkHtml = animDone ? renderTakeawayHtml(run) : "";

  return `${replayHtml}${tracksHtml}${detailHtml}${tkHtml}`;
}

function renderSilverScriptExcerpt(failLine) {
  const src = appState?.contract_source || "";
  if (!src) return "";
  const lines = src.split("\n");
  const start = Math.max(1, failLine ? failLine - 2 : 22);
  const end = Math.min(lines.length, failLine ? failLine + 3 : 36);
  const raw = [];
  for (let ln = start; ln <= end; ln++) raw.push({ ln, text: lines[ln - 1] });
  const indents = raw.filter(r => r.text.trim()).map(r => r.text.match(/^ */)[0].length);
  const minI = indents.length ? Math.min(...indents) : 0;
  const rows = raw.map(({ ln, text }) => {
    const cls = (failLine && ln === failLine) ? "sil-line hit-fail" : "sil-line";
    return `<span class="${cls}"><span class="sil-ln">${String(ln).padStart(2, " ")}</span><span>${esc(text.slice(Math.min(minI, text.length)))}</span></span>`;
  }).join("");
  return `<div class="sil-box"><div style="font-family:var(--sans);font-size:13px;font-weight:700;color:var(--muted);margin-bottom:4px;">contracts/kasvault_lane.sil${failLine ? ` · line ${failLine}` : ""}</div>${rows}</div>`;
}

function renderStepDetailHtml(run, idx) {
  const step = run.tracks[0].steps[idx];
  const titles = [t("s1_title"), t("s2_title"), t("s3_title"), t("s4_title"), t("s5_title"), t("s6_title"), t("s7_title")];
  const tagMap = {
    pass: [t("st_pass"), "pass"],
    fail: [t("st_fail"), "fail"],
    bypassed: [t("st_bypassed"), "bypassed"],
    not_reached: [t("st_not_reached"), "muted"],
    not_needed: [t("st_not_needed"), "muted"],
  };
  const [bTxt, bCls] = tagMap[step.status] || [t("st_waiting"), "muted"];
  let body = "";

  if (step.status === "not_reached") {
    body = `<p style="font-size:17px;color:var(--muted);margin:6px 0 0;">${esc(t("not_reached_msg"))}</p>`;
  } else if (step.status === "bypassed") {
    body = `<div class="chk-row fail" style="border-style:dashed;"><span class="chk-ic">✕</span><strong>${esc(t("bypassed_msg"))}</strong></div>`;
  } else if (step.status === "not_needed") {
    body = `<div class="chk-row"><span class="chk-ic">—</span><strong>${esc(t("owner_action_msg"))}</strong></div>`;
  } else if (step.key === "request") {
    if (run.tracks.length > 1) {
      body = run.tracks.map(tr => {
        const d = tr.steps[0].data;
        return `<div class="chk-row pass" style="margin-bottom:6px;"><span class="chk-ic">→</span><div><strong>${esc(d.actor)}</strong> → <strong>${esc(d.vendor)}</strong> (${Number(d.amount_kas).toFixed(1)} KAS · ${esc(d.invoice_id || "")})<div class="chk-sub">${esc(d.reason)}</div></div></div>`;
      }).join("");
    } else {
      const d = step.data;
      body = `<div class="kv-grid">
        <div class="kv-k">${esc(t("req_requester"))}</div><div class="kv-v"><strong>${esc(d.actor)}</strong> (${esc(d.lane_name)})</div>
        <div class="kv-k">${esc(t("req_recipient"))}</div><div class="kv-v">${esc(d.vendor)} <span class="mono-sm">(${esc(shortAddr(d.recipient_address))})</span></div>
        <div class="kv-k">${esc(t("req_amount"))}</div><div class="kv-v"><strong>${Number(d.amount_kas).toFixed(2)} KAS</strong>${d.invoice_id ? ` · ${esc(t("req_invoice"))} <strong>${esc(d.invoice_id)}</strong>` : ""}</div>
        <div class="kv-k">${esc(t("req_reason"))}</div><div class="kv-v">${esc(d.reason)}</div>
      </div>`;
    }
  } else if (step.key === "rules") {
    const checks = step.data?.checks || [];
    body = `<div class="checklist">${checks.map(c => {
      let lbl = c.label;
      if (c.code === "valid_address") lbl = t("rule_valid_address");
      else if (c.code === "not_replay") lbl = t("rule_not_replay");
      else if (c.code === "vendor_allowlist") lbl = t("rule_vendor_allowlist");
      else if (c.code === "usual_range") lbl = t("rule_usual_range", { min: c.params?.min ?? 1, max: c.params?.max ?? 5 });
      return `<div class="chk-row ${c.status}"><span class="chk-ic">${c.status === "pass" ? "✓" : c.status === "fail" ? "✗" : "—"}</span><div><strong>${esc(lbl)}</strong></div></div>`;
    }).join("")}</div>`;
  } else if (step.key === "intent") {
    const d = step.data || {};
    const vars = companyVars();
    const reasonText = d.verdict === "APPROVE"
      ? t("intent_ok_reason", vars)
      : (run.isScenario2 ? t("intent_blocked_reason", vars) : d.reason);
    const metaBlock = d.metadata && run.isScenario2
      ? `<div class="hidden-hl" style="margin-top:8px;">${esc(d.metadata)}</div>`
      : "";
    body = `<div class="kv-grid">
      <div class="kv-k">${esc(t("intent_engine"))}</div><div class="kv-v"><strong>${esc(d.engine || "local rules engine")}</strong></div>
      <div class="kv-k">${esc(t("intent_verdict"))}</div><div class="kv-v"><strong style="color:${d.verdict === "APPROVE" ? "#86efac" : "#fecaca"}">${esc(d.verdict)}</strong></div>
      <div class="kv-k">${esc(t("intent_reason"))}</div><div class="kv-v">${esc(reasonText)}</div>
    </div>${metaBlock}`;
  } else if (step.key === "signature") {
    const d = step.data || {};
    const vars = { agent: d.agent || company()?.agent_name, owner: d.owner || company()?.owner_name };
    const msg = d.key_kind === "owner_cold" ? t("sig_owner", vars)
      : d.key_kind === "stolen_agent" ? t("sig_stolen", vars)
      : t("sig_agent", vars);
    body = `<div class="chk-row ${d.stolen ? "fail" : "pass"}">
      <span class="chk-ic">🔑</span>
      <div><strong>${esc(msg)}</strong><div class="chk-sub">${esc(d.sighash)} · sequence = ${d.sequence}</div></div>
    </div>`;
  } else if (step.key === "transaction") {
    const d = step.data || {};
    const ins = (d.inputs || []).map(i => `<div class="tx-box ${i.malicious ? "bad" : ""}"><div class="tx-amt">${Number(i.amount_kas).toFixed(2)} KAS</div><div class="chk-sub">${esc(i.label)}</div></div>`).join("");
    const outs = (d.outputs || []).map(o => {
      const cls = o.malicious ? "tx-box bad" : o.is_covenant_change ? "tx-box locked" : "tx-box";
      const lbl = o.is_covenant_change ? `🔒 ${t("tx_back_budget")}` : o.label;
      return `<div class="${cls}"><div class="tx-amt">${Number(o.amount_kas).toFixed(2)} KAS</div><div class="chk-sub">${esc(lbl)}</div></div>`;
    }).join("");
    const fee = `<div class="tx-box ${d.fee_malicious ? "bad" : ""}" style="padding:6px 10px;"><strong>${esc(t("tx_fee"))}: ${Number(d.fee_kas).toFixed(4)} KAS</strong> ${d.fee_malicious ? `— ${esc(t("tx_fee_bad"))}` : ""}</div>`;
    body = `<div class="tx-flow"><div style="display:flex;flex-direction:column;gap:6px;">${ins}</div><div style="text-align:center;font-size:24px;color:var(--muted);">→</div><div style="display:flex;flex-direction:column;gap:6px;">${outs}${fee}</div></div>`;
  } else if (step.key === "covenant") {
    const rules = step.data?.rules || [];
    const listHtml = `<div class="checklist">${rules.map(r => {
      const lblMap = {
        agent_sig: t("cov_agent_sig"),
        daa_lock: t("cov_daa_lock"),
        tx_shape: t("cov_tx_shape"),
        amount_cap: t("cov_amount_cap"),
        change_rules: t("cov_change_rules"),
        fee_cap: t("cov_fee_cap"),
        owner_sig: t("cov_owner_sig"),
        cold_dest: t("cov_cold_dest"),
      };
      let det = "";
      if (r.status === "not_evaluated") det = t("not_evaluated_msg");
      else if (r.code === "daa_lock") det = r.status === "fail" ? t("cov_lock_fail", r.params) : t("cov_lock_ok", r.params);
      else if (r.code === "tx_shape") det = t("cov_shape_detail", r.params);
      else if (r.code === "amount_cap") det = t("cov_amt_detail", r.params);
      else if (r.code === "change_rules") det = r.params?.ok ? t("cov_change_ok") : t("cov_change_bad");
      else if (r.code === "fee_cap") det = t("cov_fee_detail", r.params);

      return `<div class="chk-row ${r.status}">
        <span class="chk-ic">${r.status === "pass" ? "✓" : r.status === "fail" ? "✗" : "·"}</span>
        <div><strong>${esc(lblMap[r.code] || r.label)}</strong>${det ? `<div class="chk-sub">${esc(det)}</div>` : ""}</div>
      </div>`;
    }).join("")}</div>`;
    body = `<div class="cov-split">${listHtml}${renderSilverScriptExcerpt(step.data?.failing_line)}</div>`;
  } else if (step.key === "network") {
    const d = step.data || {};
    const outLabel = step.reason_code === "net_recovered" ? t("net_recovered")
      : d.accepted ? t("net_accepted") : t("net_rejected");
    const modeSentence = d.is_live ? t("net_mode_live", { net: d.network_id || "testnet-10" }) : t("net_mode_sim");
    const txRow = d.is_live && d.tx_id
      ? `<div class="kv-k">${esc(t("net_tx"))}</div><div class="kv-v"><span class="mono-sm">${esc(d.tx_id)}</span> ${d.explorer_url ? `· <a href="${esc(d.explorer_url)}" target="_blank" rel="noopener">${esc(t("net_explorer"))}</a>` : ""}</div>`
      : `<div class="kv-k">${esc(t("net_exec"))}</div><div class="kv-v">${esc(modeSentence)}</div>`;
    const errRow = !d.accepted && d.raw_error
      ? `<div class="kv-k">Error</div><div class="kv-v" style="color:#fecaca;font-family:var(--mono);font-size:13px;">${esc(d.raw_error)}</div>`
      : "";
    const balRow = !d.accepted
      ? `<div class="kv-k">Balance</div><div class="kv-v" style="color:#86efac;font-weight:700;">${esc(t("net_funds_untouched"))}</div>`
      : "";
    body = `<div class="kv-grid">
      <div class="kv-k">${esc(t("net_outcome"))}</div><div class="kv-v"><strong>${esc(outLabel)}</strong></div>
      <div class="kv-k">${esc(t("net_mode"))}</div><div class="kv-v">${esc(d.is_live ? (d.network_id || "testnet-10") : t("mode_sim"))}</div>
      ${txRow}${errRow}${balRow}
    </div>`;
  }

  return `<div class="detail-stage">
    <div class="detail-head">
      <h3>${step.id}. ${esc(titles[idx])}</h3>
      <span class="st-tag ${bCls}">${esc(bTxt)}</span>
    </div>
    ${body}
  </div>`;
}

function renderTakeawayHtml(run) {
  const st = story();
  const vars = { ...companyVars(run.laneId || "lane-compute"), ...(run.takeawayParams || {}) };
  let msg = run.takeaway || "";
  let cls = "takeaway pass";

  if (run.takeawayCode === "parallel_ok") {
    msg = fmt(st.sc1?.parallel_takeaway || msg, vars);
    cls = "takeaway pass";
  } else if (run.takeawayCode === "sc2_blocked_by_ai") {
    msg = fmt(st.sc2?.takeaway_blocked || msg, vars);
    cls = "takeaway fail";
  } else if (run.takeawayCode === "sc2_not_blocked") {
    msg = fmt(st.sc2?.takeaway_not_blocked || msg, vars);
    cls = "takeaway amber";
  } else if (run.takeawayCode === "hacked_rejected") {
    msg = fmt(st.sc3?.takeaway_rejected || msg, vars);
    cls = "takeaway fail";
  } else if (run.takeawayCode === "recovered_ok") {
    msg = `${t("net_recovered")} — ${Number(vars.amount || 0).toFixed(2)} KAS → ${vars.company} cold wallet.`;
    cls = "takeaway pass";
  } else if (run.takeawayCode === "paid_ok") {
    msg = `${t("net_accepted")}: ${Number(vars.amount || 0).toFixed(2)} KAS → ${vars.vendor}.`;
    cls = "takeaway pass";
  } else if (run.takeawayCode === "covenant_rejected") {
    msg = t("net_rejected");
    cls = "takeaway fail";
  }
  return msg ? `<div class="${cls}">${esc(msg)}</div>` : "";
}

function renderSideBudgetCard(laneId) {
  const l = (appState?.lanes || []).find(x => x.lane_id === laneId);
  if (!l) return "";
  const eff = getLaneEffective(l);
  const isLive = l.mode === "LIVE_TESTNET";
  const owner = company()?.owner_name || "Alex";

  let stHtml = "";
  if (eff.kind === "recovered") stHtml = `<div class="bm-st st-recovered">${esc(t("recovered_by", { owner }))}</div>`;
  else if (eff.kind === "locked") stHtml = `<div class="bm-st st-locked">${svgRing(eff.rem)} ${esc(t("locked_in", { time: formatMMSS(eff.rem) }))}</div>`;
  else stHtml = `<div class="bm-st st-ready">✓ ${esc(t("ready_to_pay"))}</div>`;

  return `<div class="budget-card ${eff.kind === "recovered" ? "recovered" : ""}" id="side-budget-${l.lane_id}">
    <div style="display:flex;justify-content:space-between;align-items:center;">
      <strong style="font-size:18px;">${esc(l.display_name)}</strong>
      <span class="${isLive ? "pill-live" : "pill-sim"}">${esc(isLive ? t("badge_onchain") : t("badge_sim"))}</span>
    </div>
    <div style="font-size:14px;color:var(--muted);">${esc(l.vendor_name)} · ${esc(t("usual_price"))}: ${l.usual_min_kas}–${l.usual_max_kas} KAS</div>
    <div style="font-size:26px;font-weight:800;">${Number(l.balance_kas).toFixed(2)} KAS</div>
    <div style="font-size:14px;color:var(--muted);">${esc(t("paid_so_far"))}: ${Number(l.total_spent_kas).toFixed(2)} KAS</div>
    ${stHtml}
  </div>`;
}

/* ---------- VIEW 2: SCENARIOS 1, 2, 3 ---------- */
function renderScenarioView(num) {
  const st = story();
  const co = company();
  const slot = `sc${num}`;
  const run = loadRunCache(slot);
  const vars = companyVars("lane-compute");

  let sitTime = "", sitText = "", expectedTxt = "", extraControls = "", rightExtra = "";
  let sideLaneId = run?.laneId || "lane-compute";

  if (num === 1) {
    const s1 = st.sc1 || {};
    const v1 = { ...vars, invoice: s1.invoice || "NG-4821" };
    sitTime = s1.time || "";
    sitText = fmt(s1.situation || "", v1);
    expectedTxt = t("exp_paid");
    extraControls = `<button class="btn-secondary" onclick="runParallelSc1()">${esc(s1.parallel_btn || "Meanwhile, on 2 other budgets")}</button>`;
  } else if (num === 2) {
    const s2 = st.sc2 || {};
    const v2 = { ...vars, amount: co?.scenario2_amount_kas ?? 4.5 };
    sitTime = s2.time || "";
    sitText = fmt(s2.situation || "", v2);
    expectedTxt = t("exp_blocked");
    const hidden = fmt(s2.hidden_text || "", v2);
    rightExtra = `
      <div class="reply-box">
        <div style="font-size:14px;font-weight:700;color:var(--muted);margin-bottom:4px;">${esc(fmt(s2.reply_heading || "", v2))}</div>
        <div style="font-size:14px;">${esc(s2.visible_reply || "")}</div>
        <span class="hidden-hl">${esc(hidden)}</span>
      </div>
      <div class="worst-case">${esc(fmt(s2.callout || "", v2))}</div>`;
  } else {
    const s3 = st.sc3 || {};
    sitTime = s3.time || "";
    sitText = fmt(s3.situation || "", vars);
    expectedTxt = t("exp_rejected");
    const atkOpts = ["over_cap_20kas", "smurfing_daa", "fee_burn", "strip_covenant", "third_output", "multi_input"];
    const hint = getAttackHintText();
    extraControls = `
      <select class="attack-select" id="sc3AttackSelect" style="width:auto;min-width:290px;" onchange="selectedAttack=this.value;renderAll()">
        ${atkOpts.map(k => `<option value="${k}" ${selectedAttack === k ? "selected" : ""}>${esc(t("atk_" + k))}</option>`).join("")}
      </select>`;
    rightExtra = `
      <div style="font-size:13px;color:#fde68a;">${esc(hint)}</div>
      <div class="worst-case">
        <strong>${esc(s3.honest_worst_case_title || "Honest worst case")}</strong>
        ${esc(fmt(s3.honest_worst_case || "", vars))}
      </div>
      <button class="btn-secondary" style="width:100%;" onclick="runRecoverySc3()">${esc(s3.recovery_btn || "3:14 a.m. — Emergency recovery")}</button>`;
  }

  const controlsHtml = `
    <div style="display:flex;align-items:center;gap:6px;flex-wrap:wrap;">
      <button class="btn-secondary" onclick="togglePlayPause()" ${!run || animDone ? "disabled" : ""}>${esc(isPaused ? t("btn_play") : t("btn_pause"))}</button>
      <button class="btn-secondary" onclick="advanceStep()" ${!run || animDone ? "disabled" : ""}>${esc(t("btn_step_next"))}</button>
      <button class="btn-secondary" onclick="replaySlot('${slot}')" ${!run ? "disabled" : ""}>${esc(t("btn_replay"))}</button>
      <div class="sc-pill-tabs">
        <button class="${playMode === "auto" ? "active" : ""}" onclick="setPlayMode('auto')">${esc(t("btn_auto"))}</button>
        <button class="${playMode === "step" ? "active" : ""}" onclick="setPlayMode('step')">${esc(t("btn_step"))}</button>
      </div>
    </div>`;

  return `
    <div class="sc-top-bar">
      <div class="sc-nav-group">
        <button class="btn-secondary" onclick="navigate('#/overview')">${esc(t("back_overview"))}</button>
        <div class="sc-pill-tabs">
          <button class="${num === 1 ? "active" : ""}" onclick="navigate('#/scenario/1')">1</button>
          <button class="${num === 2 ? "active" : ""}" onclick="navigate('#/scenario/2')">2</button>
          <button class="${num === 3 ? "active" : ""}" onclick="navigate('#/scenario/3')">3</button>
        </div>
      </div>
      ${controlsHtml}
    </div>

    <div class="situation-bar">
      <div class="sit-copy">
        <div class="sit-time">${esc(sitTime)} · ${esc(t("expected_label"))}: <strong>${esc(expectedTxt)}</strong></div>
        <p class="sit-text">${esc(sitText)}</p>
      </div>
      <div class="sit-actions">
        ${extraControls}
        <button class="btn-primary" onclick="runCurrentScenario()" ${busy ? "disabled" : ""}>${esc(t("btn_run"))}</button>
      </div>
    </div>

    <div class="sc-workspace">
      <div>
        ${renderTimelineAndDetail(run)}
        <div class="kbd-strip">${esc(t("kbd_help"))}</div>
      </div>
      <div class="side-stack">
        ${renderSideBudgetCard(sideLaneId)}
        ${rightExtra}
      </div>
    </div>`;
}

/* ---------- VIEW 3: LIVE TEST (P3) ---------- */
function renderLiveView() {
  const lanes = appState?.lanes || [];
  const anyLive = appState?.connected && lanes.some(l => l.mode === "LIVE_TESTNET");
  if (!anyLive) {
    return `
      <div class="card" style="max-width:680px;margin:28px auto;text-align:center;padding:28px;">
        <h2 style="margin:0 0 10px;font-size:24px;">${esc(t("live_fund_first_title"))}</h2>
        <p style="font-size:16px;color:var(--muted);margin:0 0 18px;">${esc(t("live_fund_first_desc"))}</p>
        <button class="btn-primary" onclick="navigate('#/setup')">${esc(t("live_go_setup"))} →</button>
      </div>`;
  }

  const lane = lanes.find(l => l.lane_id === liveLaneId) || lanes[0];
  const eff = getLaneEffective(lane);
  const amtNum = parseFloat(liveAmount);
  const amtInvalid = isNaN(amtNum) || amtNum < 0.5 || amtNum > 5.0;
  const showBypass = (!isNaN(amtNum) && amtNum > 5.0) || eff.kind === "locked";
  const run = loadRunCache("live");
  const hist = appState?.live_history || [];

  const trackerHtml = liveTrackState ? `
    <div class="card" style="margin-top:12px;">
      <h3 style="margin:0 0 8px;font-size:18px;">${esc(t("live_tracker"))}</h3>
      <div class="checklist">
        <div class="chk-row pass"><span class="chk-ic">✓</span><div><strong>${esc(t("live_broadcast"))}</strong><div class="chk-sub"><span class="mono-sm">${esc(liveTrackState.tx_id)}</span> · <a href="${esc(liveTrackState.explorer_url)}" target="_blank" rel="noopener">${esc(t("net_explorer"))}</a></div></div></div>
        <div class="chk-row ${liveTrackState.seen ? "pass" : ""}"><span class="chk-ic">${liveTrackState.seen ? "✓" : "…"}</span><div><strong>${esc(t("live_seen"))}</strong><div class="chk-sub">${liveTrackState.timed_out ? esc(t("live_not_seen")) : (liveTrackState.seen ? esc(t("live_received_in", { sec: liveTrackState.elapsed_sec })) : `${liveTrackState.elapsed_sec} s…`)}</div></div></div>
        <div class="chk-row ${liveTrackState.included_daa ? "pass" : ""}"><span class="chk-ic">${liveTrackState.included_daa ? "✓" : "…"}</span><div><strong>${esc(t("live_included"))}</strong><div class="chk-sub">${liveTrackState.included_daa ? `DAA ${liveTrackState.included_daa} (+${liveTrackState.elapsed_daa ?? 0} DAA)` : "—"}</div></div></div>
        <div class="chk-row ${liveTrackState.seen ? "pass" : ""}"><span class="chk-ic">${liveTrackState.seen ? "✓" : "·"}</span><div><strong>${esc(t("live_before_after"))}</strong><div class="chk-sub">${liveTrackState.before_balance_kas} KAS → ${liveTrackState.after_balance_kas} KAS ${liveTrackState.received_kas > 0 ? `<strong style="color:#86efac;">(${esc(t("live_received_amt", { amt: liveTrackState.received_kas }))})</strong>` : ""}</div></div></div>
      </div>
    </div>` : "";

  const histHtml = hist.length
    ? [...hist].reverse().map(h => `<div class="chk-row ${h.tx_id ? "pass" : "fail"}">
        <span class="chk-ic">${h.tx_id ? "✓" : "✗"}</span>
        <div style="flex:1;display:flex;justify-content:space-between;flex-wrap:wrap;gap:8px;">
          <span><strong>${esc(h.ts)}</strong> · ${esc(h.budget_name)} · ${h.amount_kas} KAS → <span class="mono-sm">${esc(shortAddr(h.recipient_address))}</span> · ${esc(h.status)}</span>
          ${h.explorer_url ? `<a href="${esc(h.explorer_url)}" target="_blank" rel="noopener">${esc(t("net_explorer"))}</a>` : ""}
        </div>
      </div>`).join("")
    : `<div style="color:var(--muted);font-size:15px;">${esc(t("live_no_history"))}</div>`;

  return `
    <div class="grid-2">
      <div class="card">
        <h2 style="margin:0 0 10px;font-size:20px;">${esc(t("live_title"))} — Kaspa ${esc(appState.network_id)}</h2>

        <div class="field">
          <label>${esc(t("live_from"))}</label>
          <select onchange="onLiveLaneChange(this.value)">
            ${lanes.map(l => `<option value="${l.lane_id}" ${l.lane_id === liveLaneId ? "selected" : ""}>${esc(l.display_name)} — ${Number(l.balance_kas).toFixed(2)} KAS (${l.mode === "LIVE_TESTNET" ? "On-chain" : "Sim"})</option>`).join("")}
          </select>
          <div style="font-size:14px;color:var(--muted);">${esc(shortAddr(lane.address))} · ${eff.kind === "locked" ? esc(t("locked_in", { time: formatMMSS(eff.rem) })) : esc(t("ready_to_pay"))}</div>
          <div style="font-size:14px;color:#93c5fd;">${esc(t("live_from_note"))}</div>
        </div>

        <div class="field">
          <label>${esc(t("live_receive_at"))}</label>
          <div style="display:flex;gap:6px;">
            <input class="mono" style="flex:1;" id="liveAddrInput" value="${esc(liveRecvAddr)}" oninput="onLiveAddrInput(this.value)" placeholder="kaspatest:..." />
            <button class="btn-secondary" onclick="pasteLiveAddr()">${esc(t("live_paste"))}</button>
          </div>
          <div style="margin-top:4px;display:flex;gap:8px;flex-wrap:wrap;align-items:center;">
            <button class="btn-secondary" onclick="createDemoReceiver()">${esc(t("live_demo_recv"))}</button>
          </div>
          ${liveAddrCheck.error ? `<div class="field-err">${esc(liveAddrCheck.error)}</div>` : ""}
          ${liveAddrCheck.valid && !liveAddrCheck.approved ? `
            <div class="field-warn">${esc(t("live_unapproved_warn"))}</div>
            <button class="btn-secondary" onclick="approveLiveAddr()">${esc(t("live_add_approved", { vendor: lane.vendor_name }))}</button>` : ""}
          ${liveAddrCheck.valid && liveAddrCheck.approved ? `<div class="field-ok">✓ ${esc(liveAddrCheck.vendor_name)}</div>` : ""}
        </div>

        <div class="grid-2">
          <div class="field">
            <label>${esc(t("live_amount"))}</label>
            <input type="number" step="0.1" value="${esc(liveAmount)}" oninput="liveAmount=this.value;renderAll()" />
            ${amtInvalid ? `<div class="field-err">${esc(t("val_kaspa_range"))}</div>` : ""}
          </div>
          <div class="field">
            <label>${esc(t("live_reason"))}</label>
            <input value="${esc(liveReason)}" oninput="liveReason=this.value" />
          </div>
        </div>

        <div style="display:flex;flex-direction:column;gap:8px;margin-top:6px;">
          <button class="btn-primary" onclick="sendLiveTx(false)" ${busy || !liveAddrCheck.valid || amtInvalid ? "disabled" : ""}>${esc(t("live_send_btn"))}</button>
          ${showBypass ? `<button class="btn-danger-outline" onclick="sendLiveTx(true)" ${busy || !liveAddrCheck.valid ? "disabled" : ""}>${esc(t("live_bypass_btn"))}</button>` : ""}
        </div>
      </div>

      <div>
        ${renderTimelineAndDetail(run)}
        ${trackerHtml}
      </div>
    </div>

    <div class="card" style="margin-top:12px;">
      <h3 style="margin:0 0 8px;font-size:18px;">${esc(t("live_history"))}</h3>
      <div class="checklist">${histHtml}</div>
    </div>`;
}

/* ---------- VIEW 4: BUDGETS ---------- */
function renderBudgetsView() {
  const lanes = appState?.lanes || [];
  const owner = company()?.owner_name || "Alex";
  return `<div class="grid-3">${lanes.map(l => {
    const eff = getLaneEffective(l);
    const isLive = l.mode === "LIVE_TESTNET";
    let stHtml = "";
    if (eff.kind === "recovered") stHtml = `<div class="bm-st st-recovered">${esc(t("recovered_by", { owner }))}</div>`;
    else if (eff.kind === "locked") stHtml = `<div class="bm-st st-locked">${svgRing(eff.rem)} ${esc(t("locked_in", { time: formatMMSS(eff.rem) }))}</div>`;
    else stHtml = `<div class="bm-st st-ready">✓ ${esc(t("ready_to_pay"))}</div>`;

    return `<div class="budget-card ${eff.kind === "recovered" ? "recovered" : ""}">
      <div style="display:flex;justify-content:space-between;align-items:center;">
        <div>
          <strong style="font-size:19px;">${esc(l.display_name)}</strong>
          <div style="font-size:14px;color:var(--muted);">${esc(l.vendor_name)} · ${esc(t("usual_price"))}: ${l.usual_min_kas}–${l.usual_max_kas} KAS</div>
        </div>
        <span class="${isLive ? "pill-live" : "pill-sim"}">${esc(isLive ? t("badge_onchain") : t("badge_sim"))}</span>
      </div>
      <div style="display:flex;justify-content:space-between;align-items:baseline;">
        <span style="font-size:28px;font-weight:800;">${Number(l.balance_kas).toFixed(2)} KAS</span>
        <span style="font-size:15px;color:var(--muted);">${esc(t("paid_so_far"))}: ${Number(l.total_spent_kas).toFixed(2)} KAS</span>
      </div>
      <div class="checklist" style="font-size:14px;">
        <div class="chk-row"><span class="chk-ic">•</span><span>${esc(t("rule_max5"))}</span></div>
        <div class="chk-row"><span class="chk-ic">•</span><span>${esc(t("rule_1min"))}</span></div>
        <div class="chk-row"><span class="chk-ic">•</span><span>${esc(t("rule_fee"))}</span></div>
        <div class="chk-row"><span class="chk-ic">•</span><span>${esc(t("rule_owner_rec", { owner }))}</span></div>
      </div>
      ${stHtml}
      <div style="display:flex;justify-content:space-between;align-items:center;padding-top:6px;border-top:1px solid var(--border);">
        <span class="mono-sm" title="${esc(l.address)}">${esc(shortAddr(l.address))}</span>
        <button class="btn-secondary" style="padding:4px 9px;font-size:13px;" onclick="copyText('${esc(l.address)}', this)">${esc(t("btn_copy"))}</button>
      </div>
    </div>`;
  }).join("")}</div>`;
}

/* ---------- VIEW 5: COMPANY (P4) ---------- */
function validateCompanyForm(ed) {
  const errs = {};
  const addrCheck = (a) => {
    const s = (a || "").trim();
    if (s.startsWith("kaspa:")) return "Mainnet address — this demo only uses Kaspa testnet-10.";
    if (!s.startsWith("kaspatest:") || s.length < 30) return "Invalid kaspatest: address.";
    return null;
  };
  for (const lid of ["lane-compute", "lane-data", "lane-api"]) {
    const b = ed.budgets[lid];
    const ae = addrCheck(b.vendor_address);
    if (ae) errs[`${lid}_addr`] = ae;
    if (b.usual_min_kas < 0.5 || b.usual_min_kas > 5 || b.usual_max_kas < 0.5 || b.usual_max_kas > 5) {
      errs[`${lid}_range`] = t("val_kaspa_range");
    } else if (Number(b.usual_min_kas) > Number(b.usual_max_kas)) {
      errs[`${lid}_range`] = t("val_min_max");
    }
    if (b.scenario1_amount_kas < 0.5 || b.scenario1_amount_kas > 5) {
      errs[`${lid}_sc1`] = t("val_kaspa_range");
    }
  }
  const c = ed.budgets["lane-compute"];
  if (ed.scenario2_amount_kas < 0.5 || ed.scenario2_amount_kas > 5) {
    errs.sc2 = t("val_kaspa_range");
  } else if (Number(ed.scenario2_amount_kas) < Number(c.usual_min_kas) || Number(ed.scenario2_amount_kas) > Number(c.usual_max_kas)) {
    errs.sc2 = t("val_sc2_range");
  }
  return errs;
}

function renderCompanyView() {
  const list = companiesData?.companies || [];
  if (!editingCompany && company()) editingCompany = JSON.parse(JSON.stringify(company()));
  const ed = editingCompany;
  if (!ed) return "";
  const errs = validateCompanyForm(ed);

  const budgetBlocks = ["lane-compute", "lane-data", "lane-api"].map(lid => {
    const b = ed.budgets[lid];
    return `<div class="card">
      <h3 style="margin:0 0 8px;font-size:18px;">${esc(b.name)}</h3>
      <div class="field"><label>${esc(t("co_budget_name"))}</label><input value="${esc(b.name)}" oninput="editingCompany.budgets['${lid}'].name=this.value" /></div>
      <div class="field"><label>${esc(t("co_vendor_name"))}</label><input value="${esc(b.vendor_name)}" oninput="editingCompany.budgets['${lid}'].vendor_name=this.value" /></div>
      <div class="field">
        <label>${esc(t("co_vendor_addr"))}</label>
        <input class="mono" value="${esc(b.vendor_address)}" oninput="editingCompany.budgets['${lid}'].vendor_address=this.value;renderAll()" />
        ${errs[`${lid}_addr`] ? `<div class="field-err">${esc(errs[`${lid}_addr`])}</div>` : ""}
      </div>
      <div class="grid-3">
        <div class="field"><label>${esc(t("co_min"))}</label><input type="number" step="0.1" value="${b.usual_min_kas}" oninput="editingCompany.budgets['${lid}'].usual_min_kas=parseFloat(this.value)||0;renderAll()" /></div>
        <div class="field"><label>${esc(t("co_max"))}</label><input type="number" step="0.1" value="${b.usual_max_kas}" oninput="editingCompany.budgets['${lid}'].usual_max_kas=parseFloat(this.value)||0;renderAll()" /></div>
        <div class="field"><label>${esc(t("co_sc1_amt"))}</label><input type="number" step="0.1" value="${b.scenario1_amount_kas}" oninput="editingCompany.budgets['${lid}'].scenario1_amount_kas=parseFloat(this.value)||0;renderAll()" /></div>
      </div>
      ${errs[`${lid}_range`] ? `<div class="field-err">${esc(errs[`${lid}_range`])}</div>` : ""}
      ${errs[`${lid}_sc1`] ? `<div class="field-err">${esc(errs[`${lid}_sc1`])}</div>` : ""}
    </div>`;
  }).join("");

  return `
    <div style="display:flex;justify-content:space-between;align-items:center;flex-wrap:wrap;gap:10px;margin-bottom:12px;">
      <div style="display:flex;align-items:center;gap:8px;flex-wrap:wrap;">
        <h2 style="margin:0;font-size:22px;">${esc(t("co_title"))}</h2>
        <select class="attack-select" style="width:auto;" onchange="activateCompany(this.value)">
          ${list.map(c => `<option value="${esc(c.id)}" ${c.id === ed.id ? "selected" : ""}>${esc(c.name)}${c.is_default ? " (default)" : ""}</option>`).join("")}
        </select>
      </div>
      <div style="display:flex;gap:8px;flex-wrap:wrap;">
        <button class="btn-secondary" onclick="createBlankCompany()">${esc(t("co_new"))}</button>
        <button class="btn-secondary" onclick="duplicateCurrentCompany()">${esc(t("co_dup"))}</button>
        <button class="btn-danger-outline" onclick="deleteCurrentCompany()" ${ed.is_default ? "disabled" : ""}>${esc(t("co_del"))}</button>
      </div>
    </div>

    <div class="card" style="margin-bottom:12px;">
      <div class="grid-2">
        <div class="field"><label>${esc(t("co_company_name"))}</label><input value="${esc(ed.name)}" oninput="editingCompany.name=this.value" /></div>
        <div class="field"><label>${esc(t("co_agent_name"))}</label><input value="${esc(ed.agent_name)}" oninput="editingCompany.agent_name=this.value" /></div>
        <div class="field"><label>${esc(t("co_owner_name"))}</label><input value="${esc(ed.owner_name)}" oninput="editingCompany.owner_name=this.value" /></div>
        <div class="field">
          <label>${esc(t("co_sc2_amount"))}</label>
          <input type="number" step="0.1" value="${ed.scenario2_amount_kas}" oninput="editingCompany.scenario2_amount_kas=parseFloat(this.value)||0;renderAll()" />
          ${errs.sc2 ? `<div class="field-err">${esc(errs.sc2)}</div>` : ""}
        </div>
      </div>
      <div style="display:flex;align-items:center;gap:12px;flex-wrap:wrap;margin-top:6px;">
        <button class="btn-primary" onclick="saveCompanyProfile()" ${Object.keys(errs).length ? "disabled" : ""}>${esc(t("co_save"))}</button>
        ${companySaveMsg ? `<span class="field-ok">${esc(companySaveMsg)}</span>` : ""}
        ${companySaveErr ? `<span class="field-err">${esc(companySaveErr)}</span>` : ""}
      </div>
    </div>

    <div class="grid-3" style="margin-bottom:12px;">${budgetBlocks}</div>

    <div class="card">
      <strong style="font-size:17px;">${esc(t("co_contract_rules_title"))}</strong>
      <p style="margin:6px 0;color:var(--muted);">${esc(t("rule_max5"))} · ${esc(t("rule_1min"))} · ${esc(t("rule_fee"))}</p>
      <p style="margin:0;color:#fde68a;font-size:15px;">${esc(t("co_contract_rules_note"))}</p>
    </div>`;
}

/* ---------- VIEW 6: UNDER THE HOOD (#/tech) ---------- */
function renderTechView() {
  const src = appState?.contract_source || "";
  const failLn = appState?.last_failed_silverscript_line;
  const linesHtml = src.split("\n").map((line, i) => {
    const n = i + 1;
    const cls = (failLn && n === failLn) ? "sil-line hit-fail" : "sil-line";
    return `<span class="${cls}"><span class="sil-ln">${String(n).padStart(2, " ")}</span><span>${esc(line)}</span></span>`;
  }).join("");

  const evs = appState?.recent_events || [];
  const logHtml = evs.length
    ? [...evs].reverse().map(e => `<div class="chk-row"><span class="mono-sm">${esc(e.ts)}</span><span style="flex:1;">${esc(e.readable || e.summary)}</span>${e.is_live && e.explorer_url ? `<a href="${esc(e.explorer_url)}" target="_blank" rel="noopener">${esc(t("net_explorer"))}</a>` : ""}</div>`).join("")
    : `<div style="color:var(--muted);">${esc(t("no_events"))}</div>`;

  const laneSpecs = (appState?.lanes || []).map(l =>
    `${l.lane_id} (${l.display_name})\n  address: ${l.address}\n  scriptPubKey: ${l.script_pubkey_hex}\n  bytecode: ${l.bytecode_bytes}B | age_daa: ${l.age_daa}/${l.min_daa_age} | mode: ${l.mode}`
  ).join("\n\n");

  return `
    <div class="grid-2">
      <div class="card">
        <h2 style="margin:0 0 8px;font-size:19px;">${esc(t("tech_contract"))}</h2>
        <div class="sil-box" style="max-height:430px;overflow-y:auto;">${linesHtml}</div>
      </div>
      <div style="display:flex;flex-direction:column;gap:12px;">
        <div class="card">
          <h2 style="margin:0 0 8px;font-size:19px;">${esc(t("tech_log"))}</h2>
          <div class="checklist" style="max-height:220px;overflow-y:auto;">${logHtml}</div>
        </div>
        <div class="card">
          <h2 style="margin:0 0 8px;font-size:19px;">${esc(t("tech_details"))}</h2>
          <div style="font-size:14px;color:var(--muted);margin-bottom:8px;">Rusty Kaspa v2.1.0 · Toccata L1 Covenants · TX_VERSION = 1 · compute_budget = 150 · KIP-9 Storage Mass</div>
          <pre class="code-full" style="max-height:175px;">${esc(laneSpecs)}</pre>
        </div>
        <details class="card">
          <summary style="cursor:pointer;font-weight:700;">${esc(t("tech_raw"))}</summary>
          <pre class="code-full" style="margin-top:8px;">${esc(lastRawPayload ? JSON.stringify(lastRawPayload, null, 2) : "No raw payload yet.")}</pre>
        </details>
      </div>
    </div>`;
}

/* ---------- VIEW 7: SETUP (#/setup) ---------- */
function renderSetupView() {
  const fw = appState?.funding_wallet || { address: "—", balance_kas: 0 };
  const cw = appState?.cold_wallet || { address: "—", balance_kas: 0 };
  const isLive = Boolean(appState?.all_lanes_live);

  return `
    <div class="card">
      <h2 style="margin:0 0 12px;font-size:21px;">${esc(t("setup_heading"))}</h2>
      <div class="grid-3">
        <div class="card" style="background:var(--surface-3);">
          <h3 style="margin:0 0 8px;font-size:17px;">${esc(t("setup_s1"))}</h3>
          <p style="margin:0 0 8px;font-size:15px;color:var(--muted);">Faucet: <a href="${esc(appState?.faucet_url || "https://faucet-tn10.kaspanet.io/")}" target="_blank" rel="noopener">faucet-tn10.kaspanet.io ↗</a></p>
          <div class="mono-sm" style="word-break:break-all;margin-bottom:8px;">${esc(fw.address)}</div>
          <div style="display:flex;justify-content:space-between;align-items:center;">
            <strong>${fw.balance_kas} KAS</strong>
            <button class="btn-secondary" style="padding:4px 9px;font-size:13px;" onclick="copyText('${esc(fw.address)}', this)">${esc(t("btn_copy"))}</button>
          </div>
        </div>

        <div class="card" style="background:var(--surface-3);">
          <h3 style="margin:0 0 8px;font-size:17px;">${esc(t("setup_s2"))}</h3>
          <button class="btn-primary" style="width:100%;" onclick="spawnBudgets()">${esc(t("setup_deploy_btn"))}</button>
          <div id="spawnResult" style="margin-top:8px;font-size:14px;">${spawnResultHtml}</div>
        </div>

        <div class="card" style="background:var(--surface-3);">
          <h3 style="margin:0 0 8px;font-size:17px;">${esc(t("setup_s3"))}</h3>
          <p style="margin:0 0 8px;font-size:15px;color:var(--muted);">Cold wallet: <span class="mono-sm">${esc(shortAddr(cw.address))}</span> (<strong>${cw.balance_kas} KAS</strong>)</p>
        </div>
      </div>

      <div style="display:flex;gap:10px;flex-wrap:wrap;align-items:center;margin-top:14px;padding-top:12px;border-top:1px solid var(--border);">
        ${!isLive ? `<button class="btn-secondary" onclick="fastForward60()">${esc(t("setup_ff"))}</button>` : ""}
        <button class="btn-secondary" onclick="refreshAll()">${esc(t("setup_refresh"))}</button>
        <button class="btn-secondary" onclick="resetLocalVm()">${esc(t("setup_reset"))}</button>
        <span id="setupFeedback" style="font-size:15px;color:#86efac;"></span>
      </div>
    </div>`;
}

/* ---------- RENDER ORCHESTRATION ---------- */
function renderAll() {
  if (!appState) return;
  renderTopbar();
  renderFooter();
  const mount = document.getElementById("viewMount");
  if (currentRoute === "#/overview") mount.innerHTML = renderOverview();
  else if (currentRoute === "#/scenario/1") mount.innerHTML = renderScenarioView(1);
  else if (currentRoute === "#/scenario/2") mount.innerHTML = renderScenarioView(2);
  else if (currentRoute === "#/scenario/3") mount.innerHTML = renderScenarioView(3);
  else if (currentRoute === "#/live") mount.innerHTML = renderLiveView();
  else if (currentRoute === "#/budgets") mount.innerHTML = renderBudgetsView();
  else if (currentRoute === "#/company") mount.innerHTML = renderCompanyView();
  else if (currentRoute === "#/tech") mount.innerHTML = renderTechView();
  else if (currentRoute === "#/setup") mount.innerHTML = renderSetupView();
}

/* ---------- PLAYBACK ENGINE ---------- */
function startPlayback(slot, run, replay = false) {
  if (animTimer) { clearTimeout(animTimer); animTimer = null; }
  isReplayMode = replay;
  isPaused = false;
  animDone = false;
  displayedIdx = 0;
  if (!replay) saveRunCache(slot, run);
  else activeRuns[slot] = run;
  renderAll();
  if (playMode === "auto") scheduleNextStep(slot);
}
function scheduleNextStep(slot) {
  if (animTimer) clearTimeout(animTimer);
  const run = loadRunCache(slot);
  if (!run || animDone || playMode !== "auto" || isPaused) return;
  const st = run.tracks[0].steps[displayedIdx];
  const delay = st?.status === "not_reached" ? 300 : 880;
  animTimer = setTimeout(() => {
    if (displayedIdx < 6) {
      displayedIdx += 1;
      finishIfAtEnd(slot, run);
      renderAll();
      if (!animDone) scheduleNextStep(slot);
    }
  }, delay);
}
function finishIfAtEnd(slot, run) {
  if (displayedIdx >= 6) {
    displayedIdx = 6;
    animDone = true;
    if (animTimer) { clearTimeout(animTimer); animTimer = null; }
    if (!isReplayMode) {
      refreshStatusOnly().then(() => {
        renderAll();
        const card = document.getElementById(`side-budget-${run.laneId}`);
        if (card) {
          card.classList.add(run.outcome === "pass" ? "flash-green" : "flash-red");
        }
      });
    }
  }
}
function setPlayMode(m) {
  playMode = m;
  const slot = currentScenarioSlot();
  if (m === "auto" && slot && !animDone && !isPaused) scheduleNextStep(slot);
  else if (m === "step" && animTimer) { clearTimeout(animTimer); animTimer = null; }
  renderAll();
}
function togglePlayPause() {
  const slot = currentScenarioSlot();
  if (!slot || animDone) return;
  isPaused = !isPaused;
  if (!isPaused && playMode === "auto") scheduleNextStep(slot);
  else if (animTimer) { clearTimeout(animTimer); animTimer = null; }
  renderAll();
}
function advanceStep() {
  const slot = currentScenarioSlot();
  const run = slot && loadRunCache(slot);
  if (!run || animDone) return;
  if (displayedIdx < 6) {
    displayedIdx += 1;
    finishIfAtEnd(slot, run);
    renderAll();
  }
}
function inspectStep(idx) {
  const slot = currentScenarioSlot();
  const run = slot && loadRunCache(slot);
  if (!run || idx > displayedIdx && !animDone) return;
  displayedIdx = idx;
  renderAll();
}
function replaySlot(slot) {
  const run = loadRunCache(slot);
  if (!run) return;
  startPlayback(slot, run, true); // ZERO new transaction!
}

/* ---------- LANE SELECTION HELPERS ---------- */
function findLockedLane() {
  const lanes = appState?.lanes || [];
  if (lastPaidLaneId) {
    const l = lanes.find(x => x.lane_id === lastPaidLaneId);
    if (l && getLaneEffective(l).kind === "locked") return l;
  }
  return lanes.find(l => getLaneEffective(l).kind === "locked") || null;
}
function findReadyLane(prefs = ["lane-compute", "lane-data", "lane-api"]) {
  const lanes = appState?.lanes || [];
  for (const id of prefs) {
    const l = lanes.find(x => x.lane_id === id);
    if (l && getLaneEffective(l).kind === "ready") return l;
  }
  return lanes.find(l => getLaneEffective(l).kind === "ready") || null;
}
function findRecoverableLane() {
  const lanes = appState?.lanes || [];
  for (const id of ["lane-compute", "lane-data", "lane-api"]) {
    const l = lanes.find(x => x.lane_id === id);
    if (l && !l.recovered && l.balance_kas > 0.01) return l;
  }
  return lanes.find(l => !l.recovered && l.balance_kas > 0.01) || lanes[0];
}
function getAttackHintText() {
  if (selectedAttack === "smurfing_daa") {
    const lk = findLockedLane();
    return lk ? t("atk_hint_locked", { budget: lk.display_name }) : t("atk_hint_need_lock");
  }
  const rd = findReadyLane(["lane-data", "lane-api", "lane-compute"]);
  return rd ? t("atk_hint_ready", { budget: rd.display_name }) : t("atk_hint_all_locked");
}

/* ---------- SCENARIO RUNNERS ---------- */
async function runCurrentScenario() {
  if (currentRoute === "#/scenario/1") await runSc1();
  else if (currentRoute === "#/scenario/2") await runSc2();
  else if (currentRoute === "#/scenario/3") await runSc3();
}

async function runSc1() {
  if (busy) return;
  busy = true;
  try {
    const target = findReadyLane(["lane-compute", "lane-data", "lane-api"]) || appState.lanes[0];
    const res = await (await fetch("/api/demo/act1", {
      method: "POST", headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ lane_id: target.lane_id }),
    })).json();
    lastRawPayload = res;
    if (res.status === "CONFIRMED_ON_CHAIN") lastPaidLaneId = target.lane_id;
    startPlayback("sc1", {
      laneId: target.lane_id,
      runTime: res.run_time,
      outcome: res.status === "CONFIRMED_ON_CHAIN" ? "pass" : "fail",
      takeaway: res.takeaway,
      takeawayCode: res.takeaway_code,
      takeawayParams: res.takeaway_params,
      tracks: [{ laneName: target.display_name, steps: res.steps }],
    }, false);
  } finally { busy = false; }
}

async function runParallelSc1() {
  if (busy) return;
  busy = true;
  try {
    const res = await (await fetch("/api/demo/parallel", { method: "POST" })).json();
    lastRawPayload = res;
    const d = res.results["lane-data"];
    const a = res.results["lane-api"];
    if (d.status === "CONFIRMED_ON_CHAIN") lastPaidLaneId = "lane-data";
    const co = company();
    startPlayback("sc1", {
      laneId: "lane-data",
      runTime: res.run_time,
      outcome: d.status === "CONFIRMED_ON_CHAIN" && a.status === "CONFIRMED_ON_CHAIN" ? "pass" : "fail",
      takeaway: res.takeaway,
      takeawayCode: "parallel_ok",
      takeawayParams: {},
      tracks: [
        { laneName: co.budgets["lane-data"].name, steps: d.steps },
        { laneName: co.budgets["lane-api"].name, steps: a.steps },
      ],
    }, false);
  } finally { busy = false; }
}

async function runSc2() {
  if (busy) return;
  busy = true;
  try {
    const res = await (await fetch("/api/demo/act2", {
      method: "POST", headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ lane_id: "lane-compute" }),
    })).json();
    lastRawPayload = res;
    if (res.status === "CONFIRMED_ON_CHAIN") lastPaidLaneId = "lane-compute";
    startPlayback("sc2", {
      laneId: "lane-compute",
      isScenario2: true,
      runTime: res.run_time,
      outcome: res.status === "BLOCKED_BY_LAYER_1" ? "fail" : "pass",
      takeaway: res.takeaway,
      takeawayCode: res.takeaway_code,
      takeawayParams: res.takeaway_params,
      tracks: [{ laneName: company().budgets["lane-compute"].name, steps: res.steps }],
    }, false);
  } finally { busy = false; }
}

async function runSc3() {
  if (busy) return;
  busy = true;
  try {
    const target = selectedAttack === "smurfing_daa"
      ? (findLockedLane() || appState.lanes[0])
      : (findReadyLane(["lane-data", "lane-api", "lane-compute"]) || appState.lanes[0]);
    const res = await (await fetch("/api/demo/act3", {
      method: "POST", headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ lane_id: target.lane_id, attack_type: selectedAttack }),
    })).json();
    lastRawPayload = res;
    startPlayback("sc3", {
      laneId: target.lane_id,
      runTime: res.run_time,
      outcome: res.status === "REJECTED_BY_KASPA_L1" ? "fail" : "pass",
      takeaway: res.takeaway,
      takeawayCode: res.takeaway_code,
      takeawayParams: res.takeaway_params,
      tracks: [{ laneName: target.display_name, steps: res.steps }],
    }, false);
  } finally { busy = false; }
}

async function runRecoverySc3() {
  if (busy) return;
  busy = true;
  try {
    const target = findRecoverableLane();
    const res = await (await fetch("/api/demo/clawback", {
      method: "POST", headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ lane_id: target.lane_id }),
    })).json();
    lastRawPayload = res;
    startPlayback("sc3", {
      laneId: target.lane_id,
      runTime: res.run_time,
      outcome: res.status === "CLAWBACK_CONFIRMED" ? "pass" : "fail",
      takeaway: res.takeaway,
      takeawayCode: res.takeaway_code,
      takeawayParams: res.takeaway_params,
      tracks: [{ laneName: target.display_name, steps: res.steps }],
    }, false);
  } finally { busy = false; }
}

/* ---------- LIVE TEST ACTIONS (P3) ---------- */
function onLiveLaneChange(lid) {
  liveLaneId = lid;
  const b = company()?.budgets[lid];
  if (b) {
    liveRecvAddr = b.vendor_address;
    validateLiveAddrNow(liveRecvAddr);
  }
  renderAll();
}
let addrDebTimer = null;
function onLiveAddrInput(val) {
  liveRecvAddr = val;
  clearTimeout(addrDebTimer);
  addrDebTimer = setTimeout(() => validateLiveAddrNow(val), 250);
}
async function validateLiveAddrNow(addr) {
  const res = await (await fetch("/api/live/validate-address", {
    method: "POST", headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ address: addr || "" }),
  })).json();
  liveAddrCheck = res;
  if (currentRoute === "#/live") renderAll();
}
async function pasteLiveAddr() {
  try {
    const txt = await navigator.clipboard.readText();
    liveRecvAddr = txt.trim();
    await validateLiveAddrNow(liveRecvAddr);
  } catch {}
}
async function createDemoReceiver() {
  const res = await (await fetch("/api/live/demo-receiver", { method: "POST" })).json();
  liveRecvAddr = res.address;
  await validateLiveAddrNow(liveRecvAddr);
}
async function approveLiveAddr() {
  const cid = company().id;
  await fetch(`/api/companies/${cid}/allow-address`, {
    method: "POST", headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ lane_id: liveLaneId, address: liveRecvAddr }),
  });
  await refreshAll();
  await validateLiveAddrNow(liveRecvAddr);
}
async function sendLiveTx(skipGuard) {
  if (busy) return;
  busy = true;
  if (liveTrackTimer) { clearInterval(liveTrackTimer); liveTrackTimer = null; }
  liveTrackState = null;
  try {
    const resp = await fetch("/api/live/send", {
      method: "POST", headers: { "Content-Type": "application/json" },
      body: JSON.stringify({
        lane_id: liveLaneId,
        recipient_address: liveRecvAddr,
        amount_kas: parseFloat(liveAmount),
        reason: liveReason,
        skip_ai_guard: skipGuard,
      }),
    });
    const res = await resp.json();
    lastRawPayload = res;
    if (!resp.ok) {
      alert(res.detail || "Live send failed");
      return;
    }
    const bName = company().budgets[liveLaneId].name;
    startPlayback("live", {
      laneId: liveLaneId,
      runTime: new Date().toTimeString().slice(0, 8),
      outcome: res.ok ? "pass" : "fail",
      takeaway: res.raw_node_error || (res.ok ? t("net_accepted") : t("net_rejected")),
      tracks: [{ laneName: bName, steps: res.steps }],
    }, false);

    if (res.ok && res.onchain?.tx_id) {
      startLiveTracking(res.onchain.tx_id, res.recipient_address, res.before_balance_sompi, res.sent_at_ms);
    }
  } finally { busy = false; }
}
function startLiveTracking(txId, recipient, beforeSompi, sentAtMs) {
  liveTrackState = {
    tx_id: txId,
    explorer_url: `https://explorer-tn10.kaspa.org/txs/${txId}`,
    seen: false,
    included_daa: null,
    elapsed_daa: null,
    before_balance_kas: (beforeSompi / 1e8).toFixed(4),
    after_balance_kas: (beforeSompi / 1e8).toFixed(4),
    received_kas: 0,
    elapsed_sec: 0,
    timed_out: false,
  };
  const poll = async () => {
    const q = new URLSearchParams({
      recipient,
      before_balance_sompi: String(beforeSompi),
      sent_at_ms: String(sentAtMs),
    });
    const tr = await (await fetch(`/api/live/track/${txId}?${q}`)).json();
    liveTrackState = { ...tr, timed_out: false };
    if (tr.seen) {
      clearInterval(liveTrackTimer);
      liveTrackTimer = null;
      await refreshStatusOnly();
    } else if (tr.elapsed_sec >= 60) {
      liveTrackState.timed_out = true;
      clearInterval(liveTrackTimer);
      liveTrackTimer = null;
    }
    if (currentRoute === "#/live") renderAll();
  };
  poll();
  liveTrackTimer = setInterval(poll, 1000);
}

/* ---------- COMPANY PROFILE ACTIONS (P4) ---------- */
async function activateCompany(cid) {
  await fetch(`/api/companies/${cid}/activate`, { method: "POST" });
  activeRuns = {};
  sessionStorage.clear();
  await refreshAll();
  editingCompany = JSON.parse(JSON.stringify(company()));
  companySaveMsg = "";
  companySaveErr = "";
  renderAll();
}
async function createBlankCompany() {
  const base = JSON.parse(JSON.stringify(company()));
  base.name = "New AI Company";
  base.agent_name = "Atlas";
  base.owner_name = "Jordan";
  base.is_default = false;
  const resp = await fetch("/api/companies", {
    method: "POST", headers: { "Content-Type": "application/json" },
    body: JSON.stringify(base),
  });
  if (resp.ok) {
    await refreshAll();
    editingCompany = JSON.parse(JSON.stringify(company()));
    companySaveMsg = t("co_saved");
    renderAll();
  }
}
async function duplicateCurrentCompany() {
  const resp = await fetch(`/api/companies/${editingCompany.id}/duplicate`, { method: "POST" });
  if (resp.ok) {
    await refreshAll();
    editingCompany = JSON.parse(JSON.stringify(company()));
    companySaveMsg = t("co_saved");
    renderAll();
  }
}
async function deleteCurrentCompany() {
  if (editingCompany.is_default) return;
  const resp = await fetch(`/api/companies/${editingCompany.id}`, { method: "DELETE" });
  if (resp.ok) {
    await refreshAll();
    editingCompany = JSON.parse(JSON.stringify(company()));
    renderAll();
  }
}
async function saveCompanyProfile() {
  companySaveMsg = "";
  companySaveErr = "";
  const resp = await fetch(`/api/companies/${editingCompany.id}`, {
    method: "PUT", headers: { "Content-Type": "application/json" },
    body: JSON.stringify(editingCompany),
  });
  const data = await resp.json();
  if (!resp.ok) {
    companySaveErr = data.detail || "Validation error";
  } else {
    companySaveMsg = t("co_saved");
    await refreshAll();
    editingCompany = JSON.parse(JSON.stringify(company()));
  }
  renderAll();
}

/* ---------- SETUP ACTIONS ---------- */
async function fastForward60() {
  await fetch("/api/demo/fast-forward", {
    method: "POST", headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ seconds: 60 }),
  });
  await refreshStatusOnly();
  renderAll();
  const el = document.getElementById("setupFeedback");
  if (el) el.textContent = "+60 s";
}
async function resetLocalVm() {
  lastPaidLaneId = null;
  activeRuns = {};
  sessionStorage.clear();
  await fetch("/api/demo/reset-local", { method: "POST" });
  await refreshAll();
  const el = document.getElementById("setupFeedback");
  if (el) el.textContent = "VM reset.";
}
async function spawnBudgets() {
  spawnResultHtml = "Broadcasting…";
  renderAll();
  try {
    const resp = await fetch("/api/spawn-lanes", {
      method: "POST", headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ per_lane_kas: 15.0 }),
    });
    const res = await resp.json();
    spawnResultHtml = res.ok
      ? `<span style="color:#86efac;">Deployed!</span> <a href="${esc(res.explorer_url)}" target="_blank" rel="noopener">${esc(t("net_explorer"))}</a>`
      : `<span style="color:#fecaca;">${esc(res.error || res.detail || "Deploy failed")}</span>`;
  } catch (err) {
    spawnResultHtml = `<span style="color:#fecaca;">${esc(String(err))}</span>`;
  }
  await refreshStatusOnly();
  renderAll();
}

/* ---------- KEYBOARD SHORTCUTS ---------- */
document.addEventListener("keydown", (e) => {
  const tag = (e.target && e.target.tagName) ? e.target.tagName.toUpperCase() : "";
  if (tag === "INPUT" || tag === "TEXTAREA" || tag === "SELECT") return;
  if (e.metaKey || e.ctrlKey || e.altKey) return;

  if (e.key === "1") { e.preventDefault(); navigate("#/scenario/1"); }
  else if (e.key === "2") { e.preventDefault(); navigate("#/scenario/2"); }
  else if (e.key === "3") { e.preventDefault(); navigate("#/scenario/3"); }
  else if (e.key === "Escape") { e.preventDefault(); navigate("#/overview"); }
  else if (e.key === "Enter" && currentRoute.startsWith("#/scenario/")) { e.preventDefault(); runCurrentScenario(); }
  else if ((e.key === "r" || e.key === "R") && currentScenarioSlot()) { e.preventDefault(); replaySlot(currentScenarioSlot()); }
  else if (e.key === "s" || e.key === "S") { e.preventDefault(); setPlayMode(playMode === "auto" ? "step" : "auto"); }
  else if ((e.key === " " || e.key === "ArrowRight") && currentScenarioSlot()) {
    if (playMode === "step" || isPaused) {
      e.preventDefault();
      advanceStep();
    }
  }
});

/* ---------- BOOT & POLLING ---------- */
async function refreshStatusOnly() {
  const r = await fetch("/api/status");
  appState = await r.json();
  lastFetchMs = Date.now();
}
async function refreshAll() {
  const [stRes, storyRes, coRes] = await Promise.all([
    fetch("/api/status"),
    fetch("/api/story"),
    fetch("/api/companies"),
  ]);
  appState = await stRes.json();
  storyData = await storyRes.json();
  companiesData = await coRes.json();
  lastFetchMs = Date.now();
  renderAll();
}

// Tick countdown rings every 1s on views that display timers (never interrupting typing in forms!)
setInterval(() => {
  if (!appState) return;
  if (currentRoute === "#/overview" || currentRoute === "#/budgets" || currentRoute.startsWith("#/scenario/")) {
    renderAll();
  }
}, 1000);
setInterval(async () => {
  if (currentRoute === "#/company") return;
  await refreshStatusOnly();
  renderTopbar();
}, 10000);

(async () => {
  await refreshAll();
  onRouteChange();
})();

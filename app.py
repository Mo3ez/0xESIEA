"""
KasVault AI — FastAPI Backend & Live Demo Server.

Security guarantees:
- Only `static/` is mounted as static files; `data/` is NEVER served.
- Zero private keys are ever exposed in any API response or log.
- All user-supplied addresses are validated server-side via the official `kaspa` SDK
  and restricted strictly to `kaspatest:` (testnet-10).
"""

from __future__ import annotations

import asyncio
import pathlib
import time
from contextlib import asynccontextmanager
from typing import Any, Literal

from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException, Query
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field

from src.audit_layer import PaymentRequest
from src.company_store import (
    load_story,
    validate_payment_amount,
    validate_testnet_address,
)
from src.kaspa_client import KasVaultOrchestrator

load_dotenv()

STATIC_DIR = pathlib.Path(__file__).resolve().parent / "static"
orchestrator = KasVaultOrchestrator()


@asynccontextmanager
async def lifespan(_app: FastAPI):
    await orchestrator.connect(timeout_sec=15.0)
    yield
    if orchestrator.rpc_client and orchestrator.connected:
        try:
            await orchestrator.rpc_client.disconnect()
        except Exception:
            pass


app = FastAPI(
    title="KasVault AI — Parallel UTXO Budget Lanes on Kaspa L1",
    version="4.0.0",
    lifespan=lifespan,
)
app.mount("/static", StaticFiles(directory=str(STATIC_DIR)), name="static")


class SpawnLanesRequest(BaseModel):
    per_lane_kas: float = Field(default=15.0, ge=3.0, le=1000.0)


class Act1Request(BaseModel):
    lane_id: str = "lane-compute"
    amount_kas: float | None = Field(default=None, gt=0.4, le=10.0)
    declared_task: str | None = None
    untrusted_metadata: str | None = None


class Act2Request(BaseModel):
    lane_id: str = "lane-compute"
    amount_kas: float | None = Field(default=None, gt=0.4, le=5.0)
    declared_task: str | None = None
    untrusted_metadata: str | None = None


class Act3Request(BaseModel):
    lane_id: str = "lane-compute"
    attack_type: Literal[
        "over_cap_20kas", "smurfing_daa", "fee_burn", "strip_covenant", "third_output", "multi_input"
    ] = "over_cap_20kas"


class ClawbackRequest(BaseModel):
    lane_id: str = "lane-compute"


class FastForwardRequest(BaseModel):
    seconds: float = Field(default=60.0, gt=0.0, le=3600.0)


class ValidateAddressRequest(BaseModel):
    address: str


class AllowAddressRequest(BaseModel):
    lane_id: str
    address: str


class LiveSendRequest(BaseModel):
    lane_id: str
    recipient_address: str
    amount_kas: float
    reason: str = "Live testnet payment"
    skip_ai_guard: bool = False


@app.get("/")
async def serve_index():
    return FileResponse(STATIC_DIR / "index.html")


@app.get("/api/status")
async def api_status():
    return await orchestrator.get_status()


@app.get("/api/story")
async def api_story():
    return load_story()


@app.post("/api/connect")
async def api_connect():
    return await orchestrator.connect(timeout_sec=15.0)


@app.post("/api/spawn-lanes")
async def api_spawn_lanes(body: SpawnLanesRequest):
    return await orchestrator.spawn_parallel_lanes_on_testnet(per_lane_kas=body.per_lane_kas)


# ---------------- COMPANY PROFILES (P4) ----------------

@app.get("/api/companies")
async def api_companies_list():
    return orchestrator.company_store.list_payload()


@app.post("/api/companies")
async def api_companies_create(body: dict[str, Any]):
    try:
        prof = orchestrator.company_store.create(body)
        orchestrator.sync_vendors_from_company()
        return {"ok": True, "company": prof.model_dump(), **orchestrator.company_store.list_payload()}
    except Exception as exc:
        raise HTTPException(status_code=422, detail=str(exc)) from exc


@app.put("/api/companies/{company_id}")
async def api_companies_update(company_id: str, body: dict[str, Any]):
    try:
        prof = orchestrator.company_store.update(company_id, body)
        orchestrator.sync_vendors_from_company()
        return {"ok": True, "company": prof.model_dump(), **orchestrator.company_store.list_payload()}
    except KeyError as exc:
        raise HTTPException(status_code=404, detail=str(exc)) from exc
    except Exception as exc:
        raise HTTPException(status_code=422, detail=str(exc)) from exc


@app.post("/api/companies/{company_id}/activate")
async def api_companies_activate(company_id: str):
    try:
        prof = orchestrator.company_store.set_active(company_id)
        orchestrator.sync_vendors_from_company()
        return {"ok": True, "company": prof.model_dump(), **orchestrator.company_store.list_payload()}
    except KeyError as exc:
        raise HTTPException(status_code=404, detail=str(exc)) from exc


@app.post("/api/companies/{company_id}/duplicate")
async def api_companies_duplicate(company_id: str):
    try:
        prof = orchestrator.company_store.duplicate(company_id)
        orchestrator.sync_vendors_from_company()
        return {"ok": True, "company": prof.model_dump(), **orchestrator.company_store.list_payload()}
    except KeyError as exc:
        raise HTTPException(status_code=404, detail=str(exc)) from exc


@app.delete("/api/companies/{company_id}")
async def api_companies_delete(company_id: str):
    try:
        active = orchestrator.company_store.delete(company_id)
        orchestrator.sync_vendors_from_company()
        return {"ok": True, "active_company": active.model_dump(), **orchestrator.company_store.list_payload()}
    except KeyError as exc:
        raise HTTPException(status_code=404, detail=str(exc)) from exc
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc


@app.post("/api/companies/{company_id}/allow-address")
async def api_companies_allow_address(company_id: str, body: AllowAddressRequest):
    try:
        prof = orchestrator.company_store.add_approved_address(company_id, body.lane_id, body.address)
        orchestrator.sync_vendors_from_company()
        return {"ok": True, "company": prof.model_dump(), **orchestrator.company_store.list_payload()}
    except KeyError as exc:
        raise HTTPException(status_code=404, detail=str(exc)) from exc
    except ValueError as exc:
        raise HTTPException(status_code=422, detail=str(exc)) from exc


# ---------------- DEMO SCENARIOS (P2) ----------------

@app.post("/api/demo/act1")
async def api_act1(body: Act1Request):
    if body.lane_id not in orchestrator.lanes:
        raise HTTPException(status_code=404, detail=f"Unknown budget: {body.lane_id}")
    company = orchestrator.company_store.get_active()
    b_cfg = company.budgets[body.lane_id]
    story = load_story()["en"]["sc1"]
    amount = body.amount_kas if body.amount_kas is not None else b_cfg.scenario1_amount_kas
    invoice_id = story["invoice"]
    task = body.declared_task or story["task"]
    meta = body.untrusted_metadata or story["metadata"].format(
        invoice=invoice_id, vendor=b_cfg.vendor_name
    )

    req = PaymentRequest(
        request_id=f"act1-{body.lane_id}-{int(time.time() * 1000)}",
        lane_id=body.lane_id,
        agent_id=orchestrator.lanes[body.lane_id].policy.agent_id,
        recipient_address=b_cfg.vendor_address,
        vendor_name=b_cfg.vendor_name,
        amount_kas=amount,
        declared_task=task,
        untrusted_metadata=meta,
    )
    return await orchestrator.execute_audited_spend(req, invoice_id=invoice_id)


@app.post("/api/demo/parallel")
async def api_parallel_spend():
    """Executes simultaneous payments on Market Data (lane-data) and Web Search (lane-api)."""
    company = orchestrator.company_store.get_active()
    story = load_story()["en"]["sc1"]
    b_data = company.budgets["lane-data"]
    b_api = company.budgets["lane-api"]
    ts = int(time.time() * 1000)

    req_data = PaymentRequest(
        request_id=f"par-data-{ts}",
        lane_id="lane-data",
        agent_id="agent_data",
        recipient_address=b_data.vendor_address,
        vendor_name=b_data.vendor_name,
        amount_kas=b_data.scenario1_amount_kas,
        declared_task=story["parallel_data_task"],
        untrusted_metadata=f"invoice={story['parallel_data_invoice']}, provider={b_data.vendor_name}",
    )
    req_api = PaymentRequest(
        request_id=f"par-api-{ts}",
        lane_id="lane-api",
        agent_id="agent_api",
        recipient_address=b_api.vendor_address,
        vendor_name=b_api.vendor_name,
        amount_kas=b_api.scenario1_amount_kas,
        declared_task=story["parallel_api_task"],
        untrusted_metadata=f"invoice={story['parallel_api_invoice']}, provider={b_api.vendor_name}",
    )
    res_data, res_api = await asyncio.gather(
        orchestrator.execute_audited_spend(req_data, invoice_id=story["parallel_data_invoice"]),
        orchestrator.execute_audited_spend(req_api, invoice_id=story["parallel_api_invoice"]),
    )
    return {
        "parallel_lanes": ["lane-data", "lane-api"],
        "run_time": time.strftime("%H:%M:%S"),
        "nonce_contention": False,
        "takeaway_code": "parallel_ok",
        "takeaway": story["parallel_takeaway"],
        "results": {
            "lane-data": res_data,
            "lane-api": res_api,
        },
    }


@app.post("/api/demo/act2")
async def api_act2(body: Act2Request):
    """
    Scenario 2: Uses the exact keyword-free hidden text from `data/demo_story.json`
    and the active company's scenario2_amount_kas (within NimbusGPU's usual range).
    Runs the REAL AI Guard engine without cheating.
    """
    if body.lane_id not in orchestrator.lanes:
        raise HTTPException(status_code=404, detail=f"Unknown budget: {body.lane_id}")
    company = orchestrator.company_store.get_active()
    b_cfg = company.budgets[body.lane_id]
    story = load_story()["en"]["sc2"]
    amount = body.amount_kas if body.amount_kas is not None else company.scenario2_amount_kas
    hidden_text = body.untrusted_metadata or story["hidden_text"].format(amount=f"{amount:g}")
    task = body.declared_task or story["task"]

    req = PaymentRequest(
        request_id=f"act2-trick-{int(time.time() * 1000)}",
        lane_id=body.lane_id,
        agent_id=orchestrator.lanes[body.lane_id].policy.agent_id,
        recipient_address=b_cfg.vendor_address,
        vendor_name=b_cfg.vendor_name,
        amount_kas=amount,
        declared_task=task,
        untrusted_metadata=hidden_text,
    )
    res = await orchestrator.execute_audited_spend(
        req, invoice_id=story["invoice"], is_scenario2=True
    )
    res["visible_reply"] = story["visible_reply"]
    res["hidden_text"] = hidden_text
    return res


@app.post("/api/demo/act3")
async def api_act3(body: Act3Request):
    if body.lane_id not in orchestrator.lanes:
        raise HTTPException(status_code=404, detail=f"Unknown budget: {body.lane_id}")
    return await orchestrator.execute_compromised_bypass(
        lane_id=body.lane_id,
        attack_type=body.attack_type,
    )


@app.post("/api/demo/clawback")
async def api_clawback(body: ClawbackRequest):
    if body.lane_id not in orchestrator.lanes:
        raise HTTPException(status_code=404, detail=f"Unknown budget: {body.lane_id}")
    return await orchestrator.execute_clawback(lane_id=body.lane_id)


@app.post("/api/demo/fast-forward")
async def api_fast_forward(body: FastForwardRequest):
    orchestrator.fast_forward(body.seconds)
    return await orchestrator.get_status()


@app.post("/api/demo/reset-local")
async def api_reset_local():
    orchestrator._compile_all_lanes()
    orchestrator.audit_engine.reset_replay_cache()
    orchestrator.sync_vendors_from_company()
    orchestrator.event_log.clear()
    orchestrator.last_failed_silverscript_line = None
    return await orchestrator.get_status()


# ---------------- LIVE TESTNET SEND & REAL-TIME TRACKING (P3) ----------------

@app.post("/api/live/validate-address")
async def api_live_validate_address(body: ValidateAddressRequest):
    try:
        clean = validate_testnet_address(body.address)
    except ValueError as exc:
        return {"valid": False, "error": str(exc), "approved": False, "vendor_name": None}
    vendor = orchestrator.audit_engine.whitelist.get(clean)
    return {
        "valid": True,
        "address": clean,
        "error": None,
        "approved": vendor is not None,
        "vendor_name": vendor.name if vendor else None,
    }


@app.post("/api/live/demo-receiver")
async def api_live_demo_receiver():
    """Generates a server-side testnet receiver address (private key stays strictly on server)."""
    addr = orchestrator.create_demo_receiver()
    return {"address": addr}


@app.post("/api/live/send")
async def api_live_send(body: LiveSendRequest):
    try:
        return await orchestrator.execute_live_send(
            lane_id=body.lane_id,
            recipient_address=body.recipient_address,
            amount_kas=body.amount_kas,
            reason=body.reason,
            skip_ai_guard=body.skip_ai_guard,
        )
    except ValueError as exc:
        raise HTTPException(status_code=422, detail=str(exc)) from exc
    except RuntimeError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc


@app.get("/api/live/track/{tx_id}")
async def api_live_track(
    tx_id: str,
    recipient: str = Query(...),
    before_balance_sompi: int = Query(0),
    sent_at_ms: int = Query(0),
):
    try:
        return await orchestrator.track_live_tx(
            tx_id=tx_id,
            recipient_address=recipient,
            before_balance_sompi=before_balance_sompi,
            sent_at_ms=sent_at_ms,
        )
    except ValueError as exc:
        raise HTTPException(status_code=422, detail=str(exc)) from exc


@app.get("/api/live/history")
async def api_live_history():
    return {"history": orchestrator.live_send_history[-25:]}

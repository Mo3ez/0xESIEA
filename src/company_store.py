"""
Company profiles store (`data/companies.json`) and strict Kaspa testnet-10 address & amount validation.

Security guarantees:
- Validates all addresses server-side with the official `kaspa` SDK (`kaspa.Address.validate`).
- Explicitly rejects `kaspa:` mainnet addresses with:
  "Mainnet address — this demo only uses Kaspa testnet-10."
- NEVER stores or returns private keys.
"""

from __future__ import annotations

import copy
import json
import pathlib
import re
from typing import Any

import kaspa
from pydantic import BaseModel, Field

DATA_DIR = pathlib.Path(__file__).resolve().parent.parent / "data"
COMPANIES_FILE = DATA_DIR / "companies.json"
STORY_FILE = DATA_DIR / "demo_story.json"

MIN_PAYMENT_KAS = 0.5
MAX_PAYMENT_KAS = 5.0
LANE_IDS = ("lane-compute", "lane-data", "lane-api")


def validate_testnet_address(address: str) -> str:
    """Validate a Kaspa testnet address using the official Rusty Kaspa SDK."""
    if not isinstance(address, str):
        raise ValueError("Address must be a string.")
    addr = address.strip()
    if not addr:
        raise ValueError("Address is required.")
    if addr.startswith("kaspa:"):
        raise ValueError("Mainnet address — this demo only uses Kaspa testnet-10.")
    if not addr.startswith("kaspatest:"):
        raise ValueError("Invalid address — must start with kaspatest:.")
    if not kaspa.Address.validate(addr):
        raise ValueError("Invalid Kaspa testnet address (bad format or checksum).")
    return addr


def validate_payment_amount(amount_kas: float, allow_over_cap: bool = False) -> float:
    """Validate payment amount against Kaspa covenant bounds (0.5 to 5 KAS)."""
    try:
        val = float(amount_kas)
    except (TypeError, ValueError) as exc:
        raise ValueError("Amount must be a number.") from exc
    if val != val or val <= 0:
        raise ValueError("Amount must be greater than 0.")
    if not allow_over_cap and (val < MIN_PAYMENT_KAS or val > MAX_PAYMENT_KAS):
        raise ValueError("Kaspa rule: 0.5 to 5 KAS per payment.")
    return round(val, 4)


class BudgetConfig(BaseModel):
    name: str = Field(..., min_length=1, max_length=64)
    vendor_name: str = Field(..., min_length=1, max_length=80)
    vendor_address: str = Field(..., min_length=10, max_length=128)
    extra_approved_addresses: list[str] = Field(default_factory=list)
    usual_min_kas: float = Field(..., ge=0.5, le=5.0)
    usual_max_kas: float = Field(..., ge=0.5, le=5.0)
    scenario1_amount_kas: float = Field(..., ge=0.5, le=5.0)


class CompanyProfile(BaseModel):
    id: str = Field(..., min_length=2, max_length=64)
    is_default: bool = False
    name: str = Field(..., min_length=1, max_length=80)
    agent_name: str = Field(..., min_length=1, max_length=48)
    owner_name: str = Field(..., min_length=1, max_length=48)
    scenario2_amount_kas: float = Field(..., ge=0.5, le=5.0)
    budgets: dict[str, BudgetConfig]


def validate_company_profile(profile: CompanyProfile) -> CompanyProfile:
    """Validate all fields, addresses, ranges, and cross-field constraints."""
    for lid in LANE_IDS:
        if lid not in profile.budgets:
            raise ValueError(f"Missing budget configuration for {lid}.")
        b = profile.budgets[lid]
        b.vendor_address = validate_testnet_address(b.vendor_address)
        b.extra_approved_addresses = [
            validate_testnet_address(a) for a in b.extra_approved_addresses if a.strip()
        ]
        validate_payment_amount(b.usual_min_kas)
        validate_payment_amount(b.usual_max_kas)
        if b.usual_min_kas > b.usual_max_kas:
            raise ValueError(f"{b.name}: minimum usual price cannot exceed maximum.")
        validate_payment_amount(b.scenario1_amount_kas)

    validate_payment_amount(profile.scenario2_amount_kas)
    comp = profile.budgets["lane-compute"]
    if not (comp.usual_min_kas <= profile.scenario2_amount_kas <= comp.usual_max_kas):
        raise ValueError(
            "Keep it within the vendor's usual price, so that only the AI Guard can catch the trick."
        )
    return profile


def _slugify(text: str, existing_ids: set[str]) -> str:
    base = re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-") or "company"
    base = base[:40]
    candidate = base
    n = 2
    while candidate in existing_ids:
        candidate = f"{base}-{n}"
        n += 1
    return candidate


def default_orion_labs_profile(vendor_addresses: dict[str, str]) -> CompanyProfile:
    return CompanyProfile(
        id="orion-labs",
        is_default=True,
        name="Orion Labs",
        agent_name="Scout",
        owner_name="Alex",
        scenario2_amount_kas=4.5,
        budgets={
            "lane-compute": BudgetConfig(
                name="GPU Compute",
                vendor_name="NimbusGPU",
                vendor_address=vendor_addresses["lane-compute"],
                usual_min_kas=1.0,
                usual_max_kas=5.0,
                scenario1_amount_kas=2.0,
            ),
            "lane-data": BudgetConfig(
                name="Market Data",
                vendor_name="TickFeed",
                vendor_address=vendor_addresses["lane-data"],
                usual_min_kas=0.5,
                usual_max_kas=1.5,
                scenario1_amount_kas=1.0,
            ),
            "lane-api": BudgetConfig(
                name="Web Search",
                vendor_name="QuerySphere",
                vendor_address=vendor_addresses["lane-api"],
                usual_min_kas=0.5,
                usual_max_kas=1.5,
                scenario1_amount_kas=1.5,
            ),
        },
    )


class CompanyStore:
    """Persists company profiles in `data/companies.json`."""

    def __init__(
        self,
        vendor_addresses: dict[str, str],
        path: pathlib.Path = COMPANIES_FILE,
    ) -> None:
        self.path = path
        self.vendor_addresses = vendor_addresses
        self.active_company_id: str = "orion-labs"
        self.companies: dict[str, CompanyProfile] = {}
        self._load_or_init()

    def _load_or_init(self) -> None:
        self.path.parent.mkdir(parents=True, exist_ok=True)
        if self.path.exists():
            raw = json.loads(self.path.read_text(encoding="utf-8"))
            self.active_company_id = raw.get("active_company_id", "orion-labs")
            for item in raw.get("companies", []):
                prof = CompanyProfile(**item)
                self.companies[prof.id] = prof
        if "orion-labs" not in self.companies:
            default_prof = default_orion_labs_profile(self.vendor_addresses)
            self.companies[default_prof.id] = default_prof
            self.active_company_id = default_prof.id
            self._save()
        if self.active_company_id not in self.companies:
            self.active_company_id = "orion-labs"
            self._save()

    def _save(self) -> None:
        payload = {
            "active_company_id": self.active_company_id,
            "companies": [c.model_dump() for c in self.companies.values()],
        }
        self.path.write_text(json.dumps(payload, indent=2), encoding="utf-8")

    def get_active(self) -> CompanyProfile:
        return self.companies[self.active_company_id]

    def list_payload(self) -> dict[str, Any]:
        return {
            "active_company_id": self.active_company_id,
            "active_company": self.get_active().model_dump(),
            "companies": [c.model_dump() for c in self.companies.values()],
        }

    def set_active(self, company_id: str) -> CompanyProfile:
        if company_id not in self.companies:
            raise KeyError(f"Unknown company: {company_id}")
        self.active_company_id = company_id
        self._save()
        return self.companies[company_id]

    def create(self, data: dict[str, Any]) -> CompanyProfile:
        cid = _slugify(data.get("name", "company"), set(self.companies.keys()))
        merged = copy.deepcopy(data)
        merged["id"] = cid
        merged["is_default"] = False
        prof = validate_company_profile(CompanyProfile(**merged))
        self.companies[prof.id] = prof
        self.active_company_id = prof.id
        self._save()
        return prof

    def update(self, company_id: str, data: dict[str, Any]) -> CompanyProfile:
        if company_id not in self.companies:
            raise KeyError(f"Unknown company: {company_id}")
        existing = self.companies[company_id]
        merged = copy.deepcopy(data)
        merged["id"] = company_id
        merged["is_default"] = existing.is_default
        prof = validate_company_profile(CompanyProfile(**merged))
        self.companies[company_id] = prof
        self._save()
        return prof

    def duplicate(self, company_id: str) -> CompanyProfile:
        if company_id not in self.companies:
            raise KeyError(f"Unknown company: {company_id}")
        src = self.companies[company_id].model_dump()
        src["name"] = f"{src['name']} (Copy)"
        src["is_default"] = False
        return self.create(src)

    def delete(self, company_id: str) -> CompanyProfile:
        if company_id not in self.companies:
            raise KeyError(f"Unknown company: {company_id}")
        if self.companies[company_id].is_default:
            raise ValueError("Cannot delete the default company profile.")
        del self.companies[company_id]
        if self.active_company_id == company_id:
            self.active_company_id = "orion-labs"
        self._save()
        return self.get_active()

    def add_approved_address(self, company_id: str, lane_id: str, address: str) -> CompanyProfile:
        if company_id not in self.companies:
            raise KeyError(f"Unknown company: {company_id}")
        if lane_id not in LANE_IDS:
            raise ValueError(f"Unknown budget lane: {lane_id}")
        addr = validate_testnet_address(address)
        prof = self.companies[company_id]
        b = prof.budgets[lane_id]
        if addr != b.vendor_address and addr not in b.extra_approved_addresses:
            b.extra_approved_addresses.append(addr)
            self._save()
        return prof


def load_story(path: pathlib.Path = STORY_FILE) -> dict[str, Any]:
    if not path.exists():
        return {"en": {}, "fr": {}}
    return json.loads(path.read_text(encoding="utf-8"))

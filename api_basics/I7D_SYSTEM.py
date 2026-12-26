# FastAPI service that reads exemption requests from the I7D ABAP system over
# OData V4 (service /EXM/EXEMPTIONS_SRVDEF, ui_exemptions), using the same
# host/client as the BTP destination "I7D_EXM".
#
# Same structure and TLS handling as ER1_SYSTEM.py and
# /Users/I321724/GURU_MCP_NEW_EXM/sap_client.py.
#
# Credentials are NEVER written in this file. Put them in api_basics/.env
# (keep .env out of git):
#   I7D_USER (or I7D_USERNAME), I7D_PASSWORD   -> required
# Optional:
#   I7D_BASE_URL  (default: https://i7d.bss.net.sap)
#   I7D_CLIENT    (default: 001)
#
# Run (port 8001 so it can run next to ER1_SYSTEM on 8000):
#   cd api_basics && uvicorn I7D_SYSTEM:app --reload --port 8001

import os
import ssl
from pathlib import Path

import httpx
from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException

# Same approach as the reference project: skip TLS certificate verification
# for the SAP host (insecure; credentials are not protected against MITM).
_ssl_context = ssl.create_default_context()
_ssl_context.check_hostname = False
_ssl_context.verify_mode = ssl.CERT_NONE

load_dotenv(Path(__file__).with_name(".env"), override=True)

I7D_BASE_URL = os.getenv("I7D_BASE_URL", "https://i7d.bss.net.sap").rstrip("/")
I7D_USERNAME = os.getenv("I7D_USER") or os.getenv("I7D_USERNAME")
I7D_PASSWORD = os.getenv("I7D_PASSWORD")
I7D_CLIENT = os.getenv("I7D_CLIENT", "001")

ODATA_PATH = "/sap/opu/odata4/exm/ui_exemptions/srvd/exm/exemptions_srv/0001/"
ENTITY = "Exemption"
ACTIVE = "IsActiveEntity eq true"  # the service is draft-enabled; skip draft copies


def _q(value: str) -> str:
    """Escape a value for use inside an OData string literal."""
    return value.replace("'", "''")


# Compact default field list (the entity has ~150 fields). Pass select=... to change it.
DEFAULT_SELECT = (
    "ExemptionUUID,ExemptionIdentifier,ExemptionStatus,ExemptionStatusText,Requester,"
    "RequestReason,ResponseReason,ExemptionCheckIdentifier,RequestDate,CreatedByUser,"
    "CreatedAtDateTime,ApprovedByUser,ApprovedAtDateTime,ChangedAtDateTime"
)

app = FastAPI(
    title="I7D Exemption API",
    description="Read exemption requests from I7D via the ui_exemptions OData V4 service",
    version="1.1",
)


def _client() -> httpx.Client:
    if not (I7D_USERNAME and I7D_PASSWORD):
        raise HTTPException(
            status_code=500,
            detail="Missing I7D_USER / I7D_PASSWORD in api_basics/.env",
        )
    return httpx.Client(
        base_url=I7D_BASE_URL,
        auth=(I7D_USERNAME, I7D_PASSWORD),
        timeout=30,
        verify=_ssl_context,
        headers={"Accept": "application/json"},
    )


def _call(params: dict | None = None) -> dict:
    """GET the Exemption entity set from I7D and return the parsed OData V4 JSON."""
    query = {"sap-client": I7D_CLIENT, **(params or {})}
    try:
        with _client() as client:
            resp = client.get(f"{ODATA_PATH}{ENTITY}", params=query)
    except httpx.HTTPError as e:
        raise HTTPException(status_code=502, detail=f"cannot reach I7D: {e}")

    # Without valid basic-auth credentials I7D redirects to the SAP SSO login page.
    if resp.is_redirect:
        raise HTTPException(
            status_code=401,
            detail="I7D redirected to the SSO login page: user/password not accepted for basic auth",
        )
    if resp.status_code == 401:
        raise HTTPException(status_code=401, detail="I7D rejected the user / password")
    if resp.status_code == 403:
        raise HTTPException(status_code=403, detail="user has no authorization for the Exemption service")
    if resp.status_code == 404:
        raise HTTPException(status_code=404, detail="not found (or Exemption service not active on I7D)")
    if resp.status_code == 400 and "EXPR_PARSER_ERROR" in resp.text:
        raise HTTPException(
            status_code=400,
            detail="invalid OData expression in filter/orderby/select. "
            "Example: filter=ExemptionStatus eq 'REQUESTED' (or just use status=REQUESTED)",
        )
    if resp.is_error:
        raise HTTPException(status_code=resp.status_code, detail=resp.text[:500])
    # OData V4 returns {"@odata.context": ..., "value": [...]}
    return resp.json()


# 0. connection test: read one exemption
@app.get("/health")
def health():
    data = _call({"$top": "1", "$select": "ExemptionIdentifier,ExemptionStatus", "$filter": ACTIVE})
    return {"status": "connected", "client": I7D_CLIENT, "sample": data.get("value", [])}


# 1. READ many exemptions (newest first by default)
@app.get("/exemptions")
def get_exemptions(
    top: int = 20,
    skip: int = 0,
    status: str = "",
    requester: str = "",
    filter: str = "",
    orderby: str = "CreatedAtDateTime desc",
    select: str = DEFAULT_SELECT,
):
    """Easy filters: status=REQUESTED (or 'IN APPROVAL', APPROVED, REJECTED, ...) and
    requester=I071079. They can be combined. Newest first by default.

    Advanced: filter is a full OData expression, e.g. "ExemptionStatus eq 'IN APPROVAL'"
    (a bare word like filter=REQUESTED is NOT valid OData), orderby e.g.
    "CreatedAtDateTime asc", select e.g. "ExemptionIdentifier,ExemptionStatus,Requester"."""
    params = {"$top": str(max(1, min(top, 200))), "$skip": str(max(0, skip))}
    conditions = [ACTIVE]  # the service is draft-enabled: only real (active) records
    if status:
        conditions.append(f"ExemptionStatus eq '{_q(status)}'")
    if requester:
        conditions.append(f"Requester eq '{_q(requester)}'")
    if filter:
        conditions.append(f"({filter})")
    params["$filter"] = " and ".join(conditions)
    if orderby:
        params["$orderby"] = orderby
    if select:
        params["$select"] = select
    return _call(params).get("value", [])


# 2. READ one exemption by its number (ExemptionIdentifier)
@app.get("/exemptions/{exemption_id}")
def get_exemption(exemption_id: str):
    rows = _call(
        {"$filter": f"ExemptionIdentifier eq '{_q(exemption_id)}' and {ACTIVE}", "$top": "1"}
    ).get("value", [])
    if not rows:
        raise HTTPException(status_code=404, detail="exemption not found")
    return rows[0]

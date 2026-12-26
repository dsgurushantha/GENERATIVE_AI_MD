# FastAPI service that reads material master data (table MARA) from the
# ER1 ABAP system over OData, using the same host/client as the BTP
# destination "ER1_TEST".
#
# MARA is exposed by the standard S/4HANA API  API_PRODUCT_SRV  (entity A_Product).
# HTTP/TLS handling follows /Users/I321724/GURU_MCP_NEW_EXM/sap_client.py.
#
# Credentials are NEVER written in this file. Put them in api_basics/.env
# (keep .env out of git):
#   SAP_USERNAME (or SAP_USER), SAP_PASSWORD   -> required
# Optional:
#   SAP_BASE_URL  (default: https://ldai3er1.wdf.sap.corp:44300)
#   SAP_CLIENT    (default: 001)
#
# Run:  cd api_basics && uvicorn i7dexm:app --reload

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

SAP_BASE_URL = os.getenv("SAP_BASE_URL", "https://ldai3er1.wdf.sap.corp:44300").rstrip("/")
SAP_USERNAME = os.getenv("SAP_USERNAME") or os.getenv("SAP_USER")
SAP_PASSWORD = os.getenv("SAP_PASSWORD")
SAP_CLIENT = os.getenv("SAP_CLIENT", "001")

ODATA_PATH = "/sap/opu/odata/sap/API_PRODUCT_SRV"

app = FastAPI(
    title="ER1 MARA API",
    description="Read MARA (material master) from ER1 via API_PRODUCT_SRV",
    version="1.0",
)


def _client() -> httpx.Client:
    if not (SAP_USERNAME and SAP_PASSWORD):
        raise HTTPException(
            status_code=500,
            detail="Missing SAP_USERNAME (or SAP_USER) / SAP_PASSWORD in api_basics/.env",
        )
    return httpx.Client(
        base_url=SAP_BASE_URL,
        auth=(SAP_USERNAME, SAP_PASSWORD),
        timeout=30,
        verify=_ssl_context,
        headers={"Accept": "application/json"},
    )


def _call(path: str, params: dict | None = None) -> dict:
    """GET an OData V2 resource from ER1 and return the "d" part of the JSON."""
    query = {"sap-client": SAP_CLIENT, "$format": "json", **(params or {})}
    try:
        with _client() as client:
            resp = client.get(f"{ODATA_PATH}/{path}", params=query)
    except httpx.HTTPError as e:
        raise HTTPException(status_code=502, detail=f"cannot reach ER1: {e}")

    if resp.status_code == 401:
        raise HTTPException(status_code=401, detail="ER1 rejected the SAP username / password")
    if resp.status_code == 404:
        raise HTTPException(status_code=404, detail="not found (or API_PRODUCT_SRV is not active on ER1)")
    if resp.is_error:
        raise HTTPException(status_code=resp.status_code, detail=resp.text[:500])
    # OData V2 returns {"d": {...}} or {"d": {"results": [...]}}
    return resp.json()["d"]


# 0. connection test: read one material
@app.get("/health")
def health():
    data = _call("A_Product", {"$top": "1", "$select": "Product"})
    return {"status": "connected", "client": SAP_CLIENT, "sample": data["results"]}


# 1. READ many MARA rows (with paging)
@app.get("/materials")
def get_materials(top: int = 20, skip: int = 0, material_type: str | None = None):
    params = {"$top": str(max(1, min(top, 200))), "$skip": str(max(0, skip))}
    if material_type:
        safe = material_type.replace("'", "''")
        params["$filter"] = f"ProductType eq '{safe}'"  # MARA-MTART
    return _call("A_Product", params)["results"]


# 2. READ one MARA row by material number (MARA-MATNR)
@app.get("/materials/{material}")
def get_material(material: str):
    safe = material.replace("'", "''")
    return _call(f"A_Product('{safe}')")

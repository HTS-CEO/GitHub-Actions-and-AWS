import os
import subprocess
from typing import Dict

from fastapi import FastAPI, Header, HTTPException

ADMIN_TOKEN = os.getenv("ADMIN_TOKEN", "")

app = FastAPI(title="Admin Proxy", version="0.1.0")


def _auth(token: str | None) -> None:
    if not ADMIN_TOKEN or not token or token != f"Bearer {ADMIN_TOKEN}":
        raise HTTPException(status_code=401, detail="Unauthorized")


@app.get("/health")
def health() -> Dict[str, str]:
    return {"status": "ok"}


@app.post("/restart/{service}")
def restart_service(service: str, authorization: str | None = Header(None)) -> Dict[str, str]:
    _auth(authorization)
    try:
        subprocess.check_call(["/usr/bin/docker", "restart", service])
    except FileNotFoundError:
        # Fallback for systems where docker binary is in PATH
        subprocess.check_call(["docker", "restart", service])
    return {"status": "restarted", "service": service}


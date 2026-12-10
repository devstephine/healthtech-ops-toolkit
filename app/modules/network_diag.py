import socket, time
from fastapi import APIRouter, HTTPException, Query
from pydantic import BaseModel

router = APIRouter(prefix="/api/diagnostics", tags=["diagnostics"])

class Target(BaseModel):
    host: str
    port: int = 443

@router.get("/dns")
def dns_lookup(host: str = Query(..., min_length=1, max_length=253)):
    t0 = time.perf_counter()
    try:
        infos = socket.getaddrinfo(host, None)
    except socket.gaierror as e:
        raise HTTPException(400, f"DNS resolution failed: {e}")
    addrs = sorted({i[4][0] for i in infos})
    return {"source": "local", "host": host, "addresses": addrs,
            "elapsed_ms": round((time.perf_counter()-t0)*1000, 1)}

@router.post("/tcp")
def tcp_check(t: Target):
    t0 = time.perf_counter()
    try:
        with socket.create_connection((t.host, t.port), timeout=3):
            reachable = True
    except OSError as e:
        return {"source": "local", "host": t.host, "port": t.port,
                "reachable": False, "error": str(e),
                "elapsed_ms": round((time.perf_counter()-t0)*1000, 1)}
    return {"source": "local", "host": t.host, "port": t.port,
            "reachable": reachable,
            "elapsed_ms": round((time.perf_counter()-t0)*1000, 1)}
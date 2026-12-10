from pathlib import Path
from fastapi import FastAPI
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles

from app.db import init_db
from app.modules.incidents import router as incidents_router
from app.modules.system_diag import router as sys_router
from app.modules.network_diag import router as net_router
from app.modules.service_monitor import router as svc_router
from app.modules.automation import router as auto_router
from app.modules.security_checks import router as sec_router

BASE = Path(__file__).resolve().parent
app = FastAPI(title="HealthTech Ops Toolkit", version="0.1.0")

init_db()
app.include_router(incidents_router)
app.include_router(sys_router)
app.include_router(net_router)
app.include_router(svc_router)
app.include_router(auto_router)
app.include_router(sec_router)

@app.get("/api/health")
def health():
    return {"status": "ok", "service": "healthtech-ops-toolkit",
            "version": "0.1.0", "source": "local"}

app.mount("/static", StaticFiles(directory=BASE / "static"), name="static")

@app.get("/")
def index():
    return FileResponse(BASE / "static" / "index.html")
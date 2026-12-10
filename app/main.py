from pathlib import Path
from fastapi import FastAPI
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles

BASE = Path(__file__).resolve().parent
app = FastAPI(title="HealthTech Ops Toolkit", version="0.1.0")

from app.db import init_db
from app.modules.incidents import router as incidents_router
init_db()
app.include_router(incidents_router)

@app.get("/api/health")
def health():
    return {"status": "ok", "service": "healthtech-ops-toolkit",
            "version": "0.1.0", "source": "local"}

app.mount("/static", StaticFiles(directory=BASE / "static"), name="static")

@app.get("/")
def index():
    return FileResponse(BASE / "static" / "index.html")
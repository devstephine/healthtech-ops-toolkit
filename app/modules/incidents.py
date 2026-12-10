from datetime import datetime, timezone
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field
from app.db import get_conn

router = APIRouter(prefix="/api/incidents", tags=["incidents"])

class IncidentIn(BaseModel):
    title: str = Field(min_length=1, max_length=200)
    severity: str = Field(pattern="^(low|medium|high|critical)$")
    description: str | None = None
    findings: str | None = None
    resolution: str | None = None

class IncidentUpdate(BaseModel):
    status: str | None = Field(default=None, pattern="^(open|investigating|resolved)$")
    findings: str | None = None
    resolution: str | None = None

def _row(r): return dict(r)

@router.get("")
def list_incidents():
    with get_conn() as c:
        return [_row(r) for r in c.execute("SELECT * FROM incidents ORDER BY id DESC").fetchall()]

@router.get("/{incident_id}")
def get_incident(incident_id: int):
    with get_conn() as c:
        r = c.execute("SELECT * FROM incidents WHERE id=?", (incident_id,)).fetchone()
    if not r: raise HTTPException(404, "incident not found")
    return _row(r)

@router.post("", status_code=201)
def create_incident(payload: IncidentIn):
    with get_conn() as c:
        cur = c.execute(
            "INSERT INTO incidents(title,severity,description,findings,resolution) VALUES(?,?,?,?,?)",
            (payload.title, payload.severity, payload.description, payload.findings, payload.resolution),
        )
        r = c.execute("SELECT * FROM incidents WHERE id=?", (cur.lastrowid,)).fetchone()
    return _row(r)

@router.patch("/{incident_id}")
def update_incident(incident_id: int, payload: IncidentUpdate):
    fields = {k: v for k, v in payload.model_dump().items() if v is not None}
    if not fields: raise HTTPException(400, "no fields to update")
    fields["updated_at"] = datetime.now(timezone.utc).isoformat(timespec="seconds")
    sql = f"UPDATE incidents SET {', '.join(f'{k}=?' for k in fields)} WHERE id=?"
    with get_conn() as c:
        cur = c.execute(sql, (*fields.values(), incident_id))
        if cur.rowcount == 0: raise HTTPException(404, "incident not found")
        r = c.execute("SELECT * FROM incidents WHERE id=?", (incident_id,)).fetchone()
    return _row(r)

@router.delete("/{incident_id}", status_code=204)
def delete_incident(incident_id: int):
    with get_conn() as c:
        cur = c.execute("DELETE FROM incidents WHERE id=?", (incident_id,))
        if cur.rowcount == 0: raise HTTPException(404, "incident not found")
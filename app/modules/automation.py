import json
from datetime import datetime, timezone
from pathlib import Path
from fastapi import APIRouter

from app.modules.system_diag import system_info
from app.modules.network_diag import dns_lookup, tcp_check, Target
from app.modules.service_monitor import service_status

router = APIRouter(prefix="/api/automation", tags=["automation"])
BASE = Path(__file__).resolve().parent.parent.parent
REPORTS = BASE / "reports"

@router.post("/run")
def run_all():
    REPORTS.mkdir(exist_ok=True)
    ts = datetime.now(timezone.utc).strftime("%Y%m%d_%H%M%S")

    try: sys_data = system_info()
    except Exception as e: sys_data = {"error": str(e)}

    try: dns_data = dns_lookup("localhost")
    except Exception as e: dns_data = {"error": str(e)}

    try: tcp_data = tcp_check(Target(host="127.0.0.1", port=8000))
    except Exception as e: tcp_data = {"error": str(e)}

    try: svc_data = service_status("Spooler")
    except Exception as e: svc_data = {"error": str(e)}

    results = {
        "timestamp": ts,
        "system": sys_data,
        "dns": dns_data,
        "tcp": tcp_data,
        "service": svc_data
    }

    json_path = REPORTS / f"report_{ts}.json"
    with open(json_path, "w", encoding="utf-8") as f:
        json.dump(results, f, indent=2)

    md_path = REPORTS / f"report_{ts}.md"
    with open(md_path, "w", encoding="utf-8") as f:
        f.write(f"# Operations Report ({ts})\n\n")
        f.write("## System\n```json\n")
        f.write(json.dumps(results["system"], indent=2))
        f.write("\n```\n\n## DNS\n```json\n")
        f.write(json.dumps(results["dns"], indent=2))
        f.write("\n```\n\n## TCP\n```json\n")
        f.write(json.dumps(results["tcp"], indent=2))
        f.write("\n```\n\n## Service\n```json\n")
        f.write(json.dumps(results["service"], indent=2))
        f.write("\n```\n")

    return {"status": "success", "json_file": json_path.name, "md_file": md_path.name}
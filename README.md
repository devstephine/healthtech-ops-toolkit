# HealthTech Ops Toolkit

A local infrastructure operations dashboard for Windows.

## Prerequisites
- Python 3.10+
- PowerShell (Windows)

## Setup & Run
1. `python -m venv .venv`
2. `.\.venv\Scripts\Activate.ps1`
3. `python -m pip install -r requirements.txt`
4. `python -m uvicorn app.main:app --reload --host 127.0.0.1 --port 8000`
5. Open http://127.0.0.1:8000

## Features
- **System Diagnostics**: CPU, memory, disk (via `psutil`)
- **Network Diagnostics**: DNS resolution, TCP port checks
- **Service Checks**: Windows service status (read-only via PowerShell)
- **Security Audit**: Firewall, Defender, SMBv1 status (read-only)
- **Incident Management**: SQLite-backed CRUD
- **Automation**: Generates JSON + Markdown reports in `reports/`

## Testing
Run `python -m pytest -q`
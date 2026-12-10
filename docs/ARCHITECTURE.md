# Architecture

- **Backend**: FastAPI (`app/main.py`) serving both API and static files.
- **Frontend**: Vanilla HTML/JS/CSS (`app/static/`), no build step.
- **Database**: SQLite (`data/toolkit.db`), initialized via `app/db.py`.
- **Diagnostics**: Pure Python (`psutil`, `socket`) + PowerShell subprocesses for Windows-native checks.
- **Data Sources**: All endpoints return `source: "local"` or `source: "powershell"`. No simulated data.
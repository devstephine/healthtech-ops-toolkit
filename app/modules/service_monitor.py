import json, subprocess
from fastapi import APIRouter, HTTPException, Query

router = APIRouter(prefix="/api/diagnostics", tags=["diagnostics"])

@router.get("/service")
def service_status(name: str = Query(..., min_length=1, max_length=100)):
    ps = (
        f"$s = Get-Service -Name '{name}' -ErrorAction SilentlyContinue; "
        "if ($null -eq $s) { '{\"exists\":false}' | Write-Output } "
        "else { @{exists=$true;name=$s.Name;status=$s.Status.ToString();"
        "display=$s.DisplayName} | ConvertTo-Json -Compress }"
    )
    try:
        out = subprocess.run(
            ["powershell", "-NoProfile", "-NonInteractive", "-Command", ps],
            capture_output=True, text=True, timeout=10, check=False,
        )
    except subprocess.TimeoutExpired:
        raise HTTPException(504, "PowerShell timed out")
    if out.returncode != 0:
        raise HTTPException(500, f"PowerShell error: {out.stderr.strip()[:200]}")
    try:
        data = json.loads(out.stdout.strip())
    except json.JSONDecodeError:
        raise HTTPException(500, "Could not parse PowerShell output")
    return {"source": "powershell", "query": name, **data}
import json, subprocess
from fastapi import APIRouter

router = APIRouter(prefix="/api/security", tags=["security"])

def _run_ps(ps_script: str):
    try:
        out = subprocess.run(
            ["powershell", "-NoProfile", "-NonInteractive", "-Command", ps_script],
            capture_output=True, text=True, timeout=10, check=False,
        )
        if out.returncode != 0 or not out.stdout.strip():
            return None
        return json.loads(out.stdout.strip())
    except Exception:
        return None

@router.get("")
def security_audit():
    firewall_ps = "Get-NetFirewallProfile | Select-Object Name, Enabled | ConvertTo-Json -Compress"
    defender_ps = "Get-MpComputerStatus | Select-Object AntivirusEnabled, RealTimeProtectionEnabled | ConvertTo-Json -Compress"
    smb_ps = "@{EnableSMB1=(Get-SmbServerConfiguration).EnableSMB1Protocol} | ConvertTo-Json -Compress"

    fw = _run_ps(firewall_ps)
    df = _run_ps(defender_ps)
    smb = _run_ps(smb_ps)

    findings = []
    if isinstance(fw, dict) and not fw.get("Enabled", True):
        findings.append("Firewall is disabled.")
    elif isinstance(fw, list) and any(not p.get("Enabled") for p in fw):
        findings.append("One or more Firewall profiles are disabled.")
        
    if isinstance(df, dict) and not df.get("AntivirusEnabled", True):
        findings.append("Windows Defender Antivirus is disabled.")
        
    if isinstance(smb, dict) and smb.get("EnableSMB1"):
        findings.append("Legacy SMBv1 protocol is enabled (security risk).")

    return {
        "source": "powershell",
        "firewall": fw,
        "defender": df,
        "smbv1": smb,
        "findings": findings,
        "explanation": "Firewall should be Enabled. Defender should have Antivirus and RealTimeProtection Enabled. SMBv1 should be Disabled."
    }
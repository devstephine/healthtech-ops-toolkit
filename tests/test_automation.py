from pathlib import Path
from app.modules.automation import REPORTS

def test_automation_run(client):
    r = client.post("/api/automation/run")
    assert r.status_code == 200
    data = r.json()
    assert data["status"] == "success"
    assert data["json_file"].endswith(".json")
    assert data["md_file"].endswith(".md")
    
    # Verify files were physically created
    assert (REPORTS / data["json_file"]).exists()
    assert (REPORTS / data["md_file"]).exists()
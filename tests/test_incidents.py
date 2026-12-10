def test_create_and_list(client):
    r = client.post("/api/incidents", json={"title": "Disk full", "severity": "high"})
    assert r.status_code == 201
    iid = r.json()["id"]
    assert len(client.get("/api/incidents").json()) == 1
    assert client.get(f"/api/incidents/{iid}").json()["title"] == "Disk full"

def test_update_status(client):
    iid = client.post("/api/incidents", json={"title": "x", "severity": "low"}).json()["id"]
    r = client.patch(f"/api/incidents/{iid}", json={"status": "resolved", "resolution": "fixed"})
    assert r.status_code == 200 and r.json()["status"] == "resolved"

def test_delete(client):
    iid = client.post("/api/incidents", json={"title": "y", "severity": "low"}).json()["id"]
    assert client.delete(f"/api/incidents/{iid}").status_code == 204
    assert client.get(f"/api/incidents/{iid}").status_code == 404

def test_validation_rejects_bad_input(client):
    assert client.post("/api/incidents", json={"title": "", "severity": "bad"}).status_code == 422

def test_404(client):
    assert client.get("/api/incidents/9999").status_code == 404
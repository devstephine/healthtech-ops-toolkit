def test_security_endpoint(client):
    r = client.get("/api/security")
    assert r.status_code == 200
    b = r.json()
    assert b["source"] == "powershell"
    assert "firewall" in b and "defender" in b and "smbv1" in b
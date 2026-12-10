import socket
from unittest.mock import patch

def test_system(client):
    r = client.get("/api/diagnostics/system")
    assert r.status_code == 200
    b = r.json()
    assert b["source"] == "local"
    assert b["cpu"]["cores_logical"] >= 1
    assert b["memory"]["total_mb"] > 0

def test_dns_ok(client):
    r = client.get("/api/diagnostics/dns?host=localhost")
    assert r.status_code == 200
    assert r.json()["addresses"]

@patch("socket.getaddrinfo")
def test_dns_bad(mock_getaddrinfo, client):
    # Force a DNS resolution failure to ensure deterministic testing
    mock_getaddrinfo.side_effect = socket.gaierror("Name or service not known")
    r = client.get("/api/diagnostics/dns?host=nonexistent.invalid.tld.xyz")
    assert r.status_code == 400

def test_tcp_localhost_closed(client):
    r = client.post("/api/diagnostics/tcp", json={"host": "127.0.0.1", "port": 1})
    assert r.status_code == 200
    assert r.json()["reachable"] is False

def test_service_powershell(client):
    r = client.get("/api/diagnostics/service?name=Spooler")
    assert r.status_code == 200
    b = r.json()
    assert b["source"] == "powershell"
    assert "exists" in b
import pytest

@pytest.fixture
def client(tmp_path, monkeypatch):
    monkeypatch.setenv("TOOLKIT_DB", str(tmp_path / "t.db"))
    from app.db import init_db
    init_db()
    from fastapi.testclient import TestClient
    from app.main import app
    return TestClient(app)
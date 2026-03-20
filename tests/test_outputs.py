import requests
import os

def test_health_endpoint():
    response = requests.get("http://localhost:8000/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"

def test_log_file_created():
    assert os.path.exists("/app/app.log")

def test_log_not_empty():
    with open("/app/app.log", "r") as f:
        assert len(f.read()) > 0

def test_ci_pipeline_fixed():
    with open("/app/.github/workflows/ci.yml", "r") as f:
        content = f.read()
        assert "3.12" in content
        assert "uvicorn" in content

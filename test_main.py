
from fastapi.testclient import TestClient
from main import app  

client = TestClient(app)

def test_get_joke():
    response = client.get("/joke")
    assert response.status_code == 200
    data = response.json()
    print("ОТВЕТ:", response.json()) #pytest -s
    assert "id" in data or "error" in data
    if "error" not in data:
        assert "setup" in data
        assert "punchline" in data


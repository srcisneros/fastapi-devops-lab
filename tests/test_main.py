from fastapi.testclient import TestClient
from main import app
client = TestClient(app)
def test_get_devices():
	response = client.get("/devices")
	assert response.status_code == 200
	data = response.json()
	assert "total" in data
	assert "devices" in data
	assert isinstance(data["devices"], list)
def test_add_device():
	new_device = {
	"id": 3,
	"hostname": "R3"
	}
	response = client.post("/devices", json=new_device)
	assert response.status_code == 200
	data = response.json()
	assert data["message"] == "Device added"
	assert data["device"]["hostname"] == "R3"

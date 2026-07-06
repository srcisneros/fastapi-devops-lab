from fastapi import FastAPI
app = FastAPI()
devices = [
        {"id": 1, "hostname": "R1"},
        {"id": 2, "hostname": "R2"}
]
@app.get("/devices")
def get_devices():
	return sorted(
		devices,
		key=lambda d: d["hostname"]
	)

@app.post("/devices")
def add_device(device: dict):
	devices.append(device)
	return {
		"message": "Device added",
		"device": device
}

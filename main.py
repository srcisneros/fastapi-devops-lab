from fastapi import FastAPI
app = FastAPI()
devices = [
        {"id": 1, "hostname": "R1"},
        {"id": 2, "hostname": "R2"}
]
@app.get("/devices")
def get_devices():
        return devices

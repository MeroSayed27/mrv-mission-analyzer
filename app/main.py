from fastapi import FastAPI, HTTPException
from datetime import datetime

app = FastAPI(
    title="MRV Mission Analyzer",
    description="Simple monitoring API for environmental mission data.",
    version="1.0.0"
)

# Temporary local storage
missions = []


@app.get("/")
async def home():
    return {
        "service": "MRV Mission Analyzer",
        "status": "running"
    }


@app.post("/mission")
async def process_mission(data: dict):

    # Read incoming values
    site_id = data.get("site_id")
    sensor_id = data.get("sensor_id")
    co2 = data.get("co2")
    temperature = data.get("temperature")

    # Required fields check
    if co2 is None:
        raise HTTPException(
            status_code=422,
            detail="CO2 value is missing"
        )

    if temperature is None:
        raise HTTPException(
            status_code=422,
            detail="Temperature value is missing"
        )

    # Basic validation
    if co2 < 0 or co2 > 5000:
        raise HTTPException(
            status_code=422,
            detail="Invalid CO2 reading"
        )

    if temperature < -20 or temperature > 80:
        raise HTTPException(
            status_code=422,
            detail="Invalid temperature reading"
        )

    # Simple monitoring classification
    risk_level = "normal"

    if co2 > 1000:
        risk_level = "warning"

    if co2 > 2000:
        risk_level = "critical"

    # Store processed mission
    mission_record = {
        "timestamp": str(datetime.now()),
        "site_id": site_id,
        "sensor_id": sensor_id,
        "co2": co2,
        "temperature": temperature,
        "risk_level": risk_level,
        "validation_passed": True,
        "status": "accepted"
    }

    missions.append(mission_record)

    return {
        "message": "Sensor data processed successfully",
        "data": mission_record
    }


@app.get("/missions")
async def get_missions():
    return missions
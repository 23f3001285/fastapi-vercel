from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List
import statistics

app = FastAPI()

# Enable CORS for all origins
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["POST"],
    allow_headers=["*"],
)

class RequestBody(BaseModel):
    regions: List[str]
    threshold_ms: int

# Dummy telemetry data (replace with real file if needed)
TELEMETRY = {
    "apac": [120, 130, 150, 200, 180],
    "emea": [90, 100, 110, 300, 95],
}

@app.post("/api")
def analyze(data: RequestBody):
    result = {}

    for region in data.regions:
        values = TELEMETRY.get(region, [])
        if not values:
            continue

        result[region] = {
            "avg_latency": statistics.mean(values),
            "p95_latency": sorted(values)[int(0.95 * len(values)) - 1],
            "avg_uptime": 1.0,
            "breaches": sum(v > data.threshold_ms for v in values),
        }

    return result

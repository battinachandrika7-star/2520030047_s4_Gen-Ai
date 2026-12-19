"""FastAPI application (Week 1: health check and detection)."""
from fastapi import FastAPI
from pydantic import BaseModel

from .detector import detect

app = FastAPI(title="Privacy-Aware Prompt Processing Framework", version="0.1.0")


class DetectRequest(BaseModel):
    text: str


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/detect")
def detect_endpoint(req: DetectRequest):
    """List what was found. Real values are never returned, only type and position."""
    return {"entities": [
        {"type": e.type, "start": e.start, "end": e.end, "sensitivity": e.sensitivity}
        for e in detect(req.text)
    ]}

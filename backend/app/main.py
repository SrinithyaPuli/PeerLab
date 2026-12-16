
from fastapi import FastAPI

app = FastAPI(
    title="PeerLab API",
    description="Backend API for the PeerLab student collaboration platform.",
    version="1.0.0"
)


@app.get("/")
def root():
    return {
        "message": "Welcome to PeerLab API!",
        "status": "running"
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy"
    }

from fastapi import FastAPI
from .views import router as greeting_router

app = FastAPI(title="Hello World FastAPI MVP")

# Include the router that contains the greeting endpoint
app.include_router(greeting_router)

# Optional root path for health check
@app.get("/health")
def health_check() -> dict:
    return {"status": "ok"}

# This file can be run with: uvicorn hello_app.main:app --reload


"""AutoCare backend — minimal starting point.

Run:  uvicorn main:app --reload
Then open http://127.0.0.1:8000/docs
"""
from fastapi import FastAPI

app = FastAPI(title="AutoCare API")


@app.get("/")
def root():
    return {"status": "ok", "message": "AutoCare backend is running"}


@app.get("/health")
def health():
    return {"ok": True}

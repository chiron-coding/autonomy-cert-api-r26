from fastapi import FastAPI
from datetime import datetime

app = FastAPI()

VERSION = "1.0.0"

@app.get("/health")
def health():
    return {"status": "ok", "timestamp": datetime.utcnow().isoformat()}

@app.get("/version")
def version():
    return {"version": VERSION}
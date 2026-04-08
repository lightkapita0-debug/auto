from fastapi import FastAPI
from src.api.webhook import router as webhook_router

app = FastAPI(title="Social Media Auto Responder")

app.include_router(webhook_router, prefix="/webhook")

@app.get("/")
def read_root():
    return {"message": "Auto Responder is running !"}

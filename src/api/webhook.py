from fastapi import APIRouter, Request, Query, HTTPException
from fastapi.responses import PlainTextResponse
from src.config import META_VERIFY_TOKEN
from src.services.meta_service import process_incoming_webhook

router = APIRouter()

@router.get("/")
def verify_webhook(
    hub_mode: str = Query(None, alias="hub.mode"),
    hub_challenge: str = Query(None, alias="hub.challenge"),
    hub_verify_token: str = Query(None, alias="hub.verify_token"),
):
    """
    Webhook Verification for Meta.
    Meta sends a GET request to verify the webhook.
    """
    if hub_mode == "subscribe" and hub_verify_token == META_VERIFY_TOKEN:
        print("Webhook verified successfully!")
        return PlainTextResponse(content=hub_challenge)
    
    raise HTTPException(status_code=403, detail="Verification failed")

@router.post("/")
async def receive_webhook(request: Request):
    """
    Receive incoming messages and events from Meta platforms.
    """
    payload = await request.json()
    print("Received Webhook Payload:", payload)
    
    # Process the payload in background to immediately return 200 OK to Meta
    # Meta requires a fast 200 OK response otherwise it stops sending messages.
    process_incoming_webhook(payload)
    
    return {"status": "ok"}

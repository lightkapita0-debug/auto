import requests
from src.config import WHATSAPP_ACCESS_TOKEN, WHATSAPP_PHONE_NUMBER_ID
from src.services.gpt_service import generate_reply

def process_incoming_webhook(payload: dict):
    """
    Parses the webhook payload from Meta, extracts messages, and sends automated replies.
    """
    try:
        # Very basic parsing for WhatsApp messages format
        # Check if the payload has an entry with changes and messages
        if "entry" in payload:
            for entry in payload["entry"]:
                for change in entry.get("changes", []):
                    value = change.get("value", {})
                    # If this is a message
                    if "messages" in value:
                        for message in value["messages"]:
                            from_phone = message.get("from")
                            message_body = message.get("text", {}).get("body", "")
                            
                            if message_body:
                                print(f"Received message from {from_phone}: {message_body}")
                                
                                # 1. Generate the response with AI
                                ai_response = generate_reply(message_body)
                                
                                # 2. Send the message back via API
                                send_whatsapp_message(from_phone, ai_response)
    except Exception as e:
        print(f"Error processing webhook: {e}")

def send_whatsapp_message(to_phone: str, message: str):
    """
    Uses the Meta Graph API to send a WhatsApp message.
    """
    if not WHATSAPP_ACCESS_TOKEN or not WHATSAPP_PHONE_NUMBER_ID:
        print("Error: WhatsApp Access Token or Phone Number ID not configured.")
        return
        
    url = f"https://graph.facebook.com/v18.0/{WHATSAPP_PHONE_NUMBER_ID}/messages"
    headers = {
        "Authorization": f"Bearer {WHATSAPP_ACCESS_TOKEN}",
        "Content-Type": "application/json"
    }
    data = {
        "messaging_product": "whatsapp",
        "to": to_phone,
        "type": "text",
        "text": {"body": message}
    }
    
    print(f"Sending reply to {to_phone}: {message}")
    response = requests.post(url, headers=headers, json=data)
    
    if response.status_code == 200:
        print("Message sent successfully!")
    else:
        print(f"Failed to send message: {response.text}")

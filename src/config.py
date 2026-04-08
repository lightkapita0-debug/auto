import os
from dotenv import load_dotenv

load_dotenv()

META_VERIFY_TOKEN = os.getenv("META_VERIFY_TOKEN", "mon_super_token_secret_123")
WHATSAPP_ACCESS_TOKEN = os.getenv("WHATSAPP_ACCESS_TOKEN", "")
WHATSAPP_PHONE_NUMBER_ID = os.getenv("WHATSAPP_PHONE_NUMBER_ID", "")
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY", "")

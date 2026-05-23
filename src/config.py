import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
    GOOGLE_SHEETS_KEY_FILE = os.getenv("GOOGLE_SHEETS_KEY_FILE")
    SPREADSHEET_ID = os.getenv("SPREADSHEET_ID")
    WHATSAPP_API_URL = os.getenv("WHATSAPP_API_URL")
    WHATSAPP_TOKEN = os.getenv("WHATSAPP_TOKEN")
    WHATSAPP_GROUP_ID = os.getenv("WHATSAPP_GROUP_ID")
    
    # Configurações do modelo
    GEMINI_MODEL = "gemini-2.0-flash" 

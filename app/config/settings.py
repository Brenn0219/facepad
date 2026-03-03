import os
from dotenv import load_dotenv

load_dotenv()

class Settings:
    SHAREPOINT_EMAIL = os.getenv("SHAREPOINT_EMAIL")
    SHAREPOINT_PASSWORD = os.getenv("SHAREPOINT_PASSWORD")
    SHAREPOINT_SPREADSHEET = os.getenv("SHAREPOINT_SPREADSHEET")
    POLLING_INTERVAL = int(os.getenv("POLLING_INTERVAL", 30))

settings = Settings()
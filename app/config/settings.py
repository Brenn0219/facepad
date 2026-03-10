import os
from dotenv import load_dotenv

load_dotenv()

SHAREPOINT_URL = os.getenv("SHAREPOINT_URL")
ZKBIO_URL = os.getenv("ZKBIO_URL")

SHAREPOINT_USER = os.getenv("SHAREPOINT_USER")
SHAREPOINT_PASSWORD = os.getenv("SHAREPOINT_PASSWORD")

ZKBIO_USER = os.getenv("ZKBIO_USER")
ZKBIO_PASSWORD = os.getenv("ZKBIO_PASSWORD")

DOWNLOAD_PATH = os.path.join(os.getcwd(), "downloads")
IMG_PATH = os.path.join(os.getcwd(), "img")

LOOP_INTERVAL = 300  # segundos (5 minutos)
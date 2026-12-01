import os
from dotenv import load_dotenv

load_dotenv()

UI_BASE_URL = os.getenv("UI_BASE_URL", "https://cinescope.example.com")
AUTH_BASE_URL = os.getenv("AUTH_BASE_URL", "https://auth.cinescope.example.com")
MOVIES_BASE_URL = os.getenv("MOVIES_BASE_URL", "https://api.cinescope.example.com")

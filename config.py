import os
from dotenv import load_dotenv

load_dotenv()

AWS_ACCESS_KEY_ID = os.getenv("AWS_ACCESS_KEY_ID")
AWS_SECRET_ACCESS_KEY = os.getenv("AWS_SECRET_ACCESS_KEY")
AWS_REGION = os.getenv("AWS_REGION", "ap-southeast-1")
CACHE_BUCKET = os.getenv("CACHE_BUCKET", "weather-dash-cache")
CITIES = ["Kuala Lumpur", "Penang", "Johor Bahru", "Singapore"]
DEBUG = os.getenv("DEBUG", "false").lower() == "true"

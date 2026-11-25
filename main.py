import os

from dotenv import load_dotenv

load_dotenv()
api_key = os.getenv("RAWG_API_KEY", "").strip()
print("API key configured: ", bool(api_key and api_key != "your_api_key_here"))

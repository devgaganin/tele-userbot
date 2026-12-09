import os

api_id = os.getenv("API_ID", "").strip()
try:
    API_ID = int(api_id) if api_id else None
except ValueError as exc:
    raise ValueError("API_ID must be an integer.") from exc

API_HASH = os.getenv("API_HASH", "").strip()
SESSION_STRING = os.getenv("SESSION_STRING", "").strip()
UNPLASH_API = os.getenv("UNSPLASH_KEY", os.getenv("UNPLASH_API", "")).strip()

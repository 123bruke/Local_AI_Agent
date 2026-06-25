"""
config/settings.py
──────────────────
API key and model configuration.
Get a free Gemini key at: https://aistudio.google.com/app/apikey
"""

import os

GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY", "AQ.Ab8RN6IRd2qVrWWDY_iAuhVzd0u0rU_yUcJXRmvlbHCrRxmnkQ")
GEMINI_MODEL   = "gemini-2.5-flash"

# Expose the key to all LangChain components
os.environ["GOOGLE_API_KEY"] = GOOGLE_API_KEY

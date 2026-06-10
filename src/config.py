import os
from dotenv import load_dotenv

load_dotenv()

OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY")
LLM_MODEL = os.getenv("LLM_MODEL")
LLM_API_URL = os.getenv("LLM_API_URL")

if not OPENROUTER_API_KEY:
    raise ValueError("OPENROUTER_API_KEY не задан в .env")
if not LLM_MODEL:
    raise ValueError("LLM_MODEL не задан в .env")
if not LLM_API_URL:
    raise ValueError("LLM_API_URL не задан в .env")
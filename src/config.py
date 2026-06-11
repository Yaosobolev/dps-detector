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

DADATA_API_KEY = os.getenv("DADATA_API_KEY")
DADATA_SECRET_KEY = os.getenv("DADATA_SECRET_KEY")
CITY = os.getenv("CITY")

if not DADATA_API_KEY:
    raise ValueError("DADATA_API_KEY не задан в .env")
if not DADATA_SECRET_KEY:
    raise ValueError("DADATA_SECRET_KEY не задан в .env")
if not CITY:
    raise ValueError("CITY не задан в .env")
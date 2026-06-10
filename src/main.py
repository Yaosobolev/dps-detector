from fastapi import FastAPI, HTTPException
from openai import OpenAI
from src.config import OPENROUTER_API_KEY, LLM_API_URL, LLM_MODEL
from src.schemas import BatchInput, BatchDPSResponse

app = FastAPI()

ai_client = OpenAI(
    base_url=LLM_API_URL,
    api_key=OPENROUTER_API_KEY,
    # default_headers={
    #    "HTTP-Referer": "<YOUR_SITE_URL>", # Optional. Site URL for rankings on openrouter.ai.
    # "X-OpenRouter-Title": "<YOUR_SITE_NAME>", # Optional. Site title for rankings on openrouter.ai
    # }
)

@app.post("/analyze-batch", response_model=BatchDPSResponse)
async def analyze_batch(payload: BatchInput):
    if not payload.messages:
        raise HTTPException(status_code=400, detail="Список сообщений пуст")

    formatted_messages = "\n".join([f"{i+1}. {text}" for i, text in enumerate(payload.messages)])

    try:
        completion = ai_client.beta.chat.completions.parse(
            model=LLM_MODEL,
            messages=[
                {
                    "role": "system",
                    "content": (
                        "Ты - дорожный ассистент. Проанализируй список сообщений из водительского чата. "
                        "Определи, какие из них сообщают о наличии ГАИ/ДПС. "
                        "Верни структурированный ответ строго по заданной JSON-схеме для каждого сообщения."
                    )
                },
                {"role": "user", "content": formatted_messages},
            ],
            extra_body={
                "provider": {
                    "sort": "throughput", 
                }
            },
            response_format=BatchDPSResponse,
        )
        
        return completion.choices[0].message.parsed

    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Ошибка OpenRouter: {str(e)}")
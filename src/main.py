from fastapi import FastAPI, HTTPException
from openai import OpenAI
from dadata import Dadata
from src.config import OPENROUTER_API_KEY, LLM_API_URL, LLM_MODEL, DADATA_API_KEY, DADATA_SECRET_KEY, CITY  
from src.schemas import BatchInput, BatchDPSResponse, LocationCoordinates
from src.utils import get_coordinates

app = FastAPI()

dadata_client = Dadata(DADATA_API_KEY, DADATA_SECRET_KEY)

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
                            "Ты - эксперт по анализу дорожного трафика и модератор водительских чатов. "
                            "Твоя задача - проанализировать пронумерованный список сообщений и для КАЖДОГО сообщения строго вернуть объект в формате JSON-схемы.\n\n"
    
                            "ПРАВИЛА АНАЛИЗА:\n"
                            "1. Определение ГАИ (is_gai):\n"
                            "   - Выставляй true, только если в тексте ИДЕТ РЕЧЬ о присутствии сотрудников ДПС/ГАИ, засадах, патрулях или проверках.\n"
                            "   - Жаргон ГАИ: 'кислые', 'зеленые', 'экипаж', 'машинка', 'работают', 'штормят', 'чисто/не чисто', 'пастухи', 'казаки'.\n"
                            "   - Выставляй false, если это просто дорожный вопрос (например, 'где купить резину?') или сообщение о ДТП/пробке без упоминания ГАИ.\n\n"
    
                            "2. Извлечение локации (location):\n"
                            "   - Пиши СТРОГО текстовое название улицы, перекрестка или ориентира, БЕЗ названия города.\n"
                            "   - Очищай адрес от сленга: вместо 'на Ленина у радика' пиши 'улица Ленина, возле Радиотехнического университета'.\n"
                            "   - Если указан перекресток, пиши в формате: 'перекресток улицы Ново-Садовой и улицы Первомайской'.\n"
                            "   - Если конкретного адреса или понятного ориентира в тексте нет, пиши null.\n\n"
      
                            "3. Исходный текст (raw_text):\n"
                            "   - Всегда возвращай оригинальный текст сообщения без изменений.\n\n"
    
                            "КРИТИЧЕСКОЕ ПРАВИЛО: Ответ должен содержать только валидный JSON, соответствующий схеме. Никакого лишнего текста, вступлений или Markdown-разметки (```json)."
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
        
        parsed_response = completion.choices[0].message.parsed
        
        for report in parsed_response.reports:
            if report.is_gai and report.location:
                coords = get_coordinates(client=dadata_client, location_name=report.location)
                if coords:
                    report.coordinates = LocationCoordinates(**coords)
        
        return parsed_response

    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Ошибка OpenRouter: {str(e)}")
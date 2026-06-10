# DPS Detector Microservice

## Быстрый запуск

### 1. Клонировать репозиторий

```bash
git clone https://github.com/your-username/dps-detector.git
cd dps-detector
```

### 2. Настроить окружение

```bash
touch .env
```

Содержимое `.env`:

```text
LLM_API_BASE=https://openrouter.ai/api/v1
LLM_API_KEY=your_api_key_here
LLM_MODEL=name_llm_model
```

### 3. Запуск

```bash
uv run uvicorn main:app --reload
```

После команды запуска сервер будет доступен по адресу `http://127.0.0.1:8000`.

## Эндпоинты

### 1. Анализ сообщений

POST http://127.0.0.1:8000/analyze-batch

Тело запроса:

```json
{
  "messages": [
    "На Ленина у Магнита кислые экипаж штормит тонировку",
    "Ребят, подкажите где сход-развал сделать нормально?",
    "Чистые на кольце трубного, все спокойно"
  ]
}
```

Тело ответа:

```json
{
  "reports": [
    {
      "is_gai": true,
      "raw_text": "На Гагарина у самолета экипаж штормит тонировку"
    },
    {
      "is_gai": false,
      "raw_text": "Ребят, где можно незамерзайки купить хорошей?"
    },
    {
      "is_gai": true,
      "raw_text": "Кислые на кольце трубного, аккуратнее"
    }
  ]
}
```

from fastapi import Depends, FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.security import HTTPBearer
import logging

from .config import settings
from .models import GenerateRequest, GenerateResponse, HealthResponse, ModelsResponse
from .services.gemini_service import GeminiService
from .auth import verify_api_key, verify_api_key_header

# Настройка логирования
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Создание FastAPI приложения
app = FastAPI(
    title="Text Generation API",
    description="API для генерации текстов с помощью Google Gemini",
    version="1.0.0"
)

# CORS middleware для работы с фронтендом
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # В продакшене указать конкретные домены
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Инициализация сервиса
gemini_service = GeminiService(settings.GEMINI_API_KEY)

@app.post("/generate", response_model=GenerateResponse)
async def generate_text(request: GenerateRequest, api_key: str = Depends(verify_api_key_header)):
    """Генерация текста"""
    try:
        logger.info(f"Запрос от API ключа: {api_key[:10]}...")
        result = await gemini_service.generate_text(
            prompt=request.prompt,
            model=request.model,
            temperature=request.temperature,
            max_output_tokens=request.max_output_tokens
        )
        return GenerateResponse(**result)
    
    except Exception as e:
        logger.error(f"Ошибка генерации: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/models", response_model=ModelsResponse)
async def get_models(api_key: str = Depends(verify_api_key_header)):
    """Получить доступные модели"""
    models = gemini_service.get_available_models()
    return ModelsResponse(available_models=models)

@app.get("/health", response_model=HealthResponse)
async def health_check():
    """Проверка здоровья API"""
    return HealthResponse(
        status="healthy",
        message="Text Generation API работает нормально",
        version="1.0.0"
    )

@app.get("/")
async def root():
    """Корневой эндпоинт"""
    return {
        "message": "Text Generation API",
        "version": "1.0.0",
        "endpoints": {
            "generate": "/generate",
            "models": "/models", 
            "health": "/health",
            "docs": "/docs"
        }
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "src.main:app", 
        host=settings.HOST, 
        port=settings.PORT, 
        reload=settings.DEBUG
    )

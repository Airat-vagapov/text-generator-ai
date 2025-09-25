from google import genai
from typing import Dict, Any
import logging

logger = logging.getLogger(__name__)

class GeminiService:
    def __init__(self, api_key: str):
        self.client = genai.Client(api_key=api_key)
    
    async def generate_text(
        self, 
        prompt: str, 
        model: str = "gemini-2.5-flash",
        temperature: float = 0.7,
        max_output_tokens: int = 1000
    ) -> Dict[str, Any]:
        """Генерация текста через Gemini API"""
        try:
            generation_config = {
                "temperature": temperature,
                "max_output_tokens": max_output_tokens,
            }
            
            response = self.client.models.generate_content(
                model=model,
                contents=prompt,
                config=generation_config
            )
            
            return {
                "generated_text": response.text,
                "model_used": model,
                "success": True,
                "tokens_used": len(response.text.split())  # Примерная оценка
            }
            
        except Exception as e:
            logger.error(f"Ошибка генерации текста: {str(e)}")
            raise Exception(f"Ошибка Gemini API: {str(e)}")

    def get_available_models(self) -> list[str]:
        """Получить список доступных моделей"""
        return [
            "gemini-2.5-flash",
            "gemini-2.5-pro",
            "gemini-1.5-flash",
            "gemini-1.5-pro"
        ]

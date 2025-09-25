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
        temperature: float = 0.9,
        max_output_tokens: int = 500
    ) -> Dict[str, Any]:
        """Генерация текста через Gemini API с улучшенной обработкой ошибок"""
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
            
            # Проверяем, что ответ не пустой
            if response is None:
                raise Exception("API вернул пустой ответ")
            
            # Проверяем наличие текста в ответе
            generated_text = getattr(response, 'text', None)
            
            if generated_text is None or generated_text.strip() == "":
                # Проверяем причину блокировки или ошибки
                if hasattr(response, 'prompt_feedback'):
                    feedback = response.prompt_feedback
                    if hasattr(feedback, 'block_reason'):
                        raise Exception(f"Контент заблокирован: {feedback.block_reason}")
                
                if hasattr(response, 'candidates') and response.candidates:
                    candidate = response.candidates[0]
                    if hasattr(candidate, 'finish_reason'):
                        finish_reason = candidate.finish_reason
                        if finish_reason == "SAFETY":
                            raise Exception("Контент заблокирован фильтром безопасности")
                        elif finish_reason == "MAX_TOKENS":
                            raise Exception("Превышен лимит токенов")
                        elif finish_reason == "OTHER":
                            raise Exception("Генерация прервана по неизвестной причине")
                
                raise Exception("API вернул пустой текст без указания причины")
            
            # Подсчитываем примерное количество токенов
            token_count = len(generated_text.split()) if generated_text else 0
            
            return {
                "generated_text": generated_text,
                "model_used": model,
                "success": True,
                "tokens_used": token_count
            }
            
        except Exception as e:
            logger.error(f"Ошибка генерации текста: {str(e)}")
            # Переброс исключения с более понятным сообщением
            if "NoneType" in str(e):
                raise Exception("API вернул пустой ответ. Попробуйте изменить запрос или повторить позже")
            raise Exception(f"Ошибка Gemini API: {str(e)}")

    def get_available_models(self) -> list[str]:
        """Получить список доступных моделей"""
        return [
            "gemini-2.5-flash",
            "gemini-2.5-pro", 
            "gemini-1.5-flash",
            "gemini-1.5-pro"
        ]

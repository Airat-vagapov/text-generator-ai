import os
from dotenv import load_dotenv
import secrets

load_dotenv()


class Settings:
    GEMINI_API_KEY: str = os.getenv("GEMINI_API_KEY")
    AP_SECRET_KEY: str = os.getenv("API_SECRET_KEY", secrets.token_urlsafe(32))
    DEBUG: bool = os.getenv("DEBUG", "False").lower() == "true"
    HOST: str = os.getenv("HOST", "0.0.0.0")
    PORT: int = int(os.getenv("PORT", 8000))

    # Список разрешенных API ключей
    ALLOWED_API_KEYS: list = os.getenv("ALLOWED_API_KEYS", "").split(",")

    def __init__(self):
        if not self.GEMINI_API_KEY:
            raise ValueError("GEMINI_API_KEY не установлен в переменных окружения")

            # Если не заданы API ключи, создаем один по умолчанию
        if not self.ALLOWED_API_KEYS or self.ALLOWED_API_KEYS == [""]:
            default_key = f"tk-{secrets.token_urlsafe(24)}"
            self.ALLOWED_API_KEYS = [default_key]
            print(f"🔑 Сгенерирован API ключ: {default_key}")


settings = Settings()

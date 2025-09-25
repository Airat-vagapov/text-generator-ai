from pydantic import BaseModel, Field
from typing import Optional

class GenerateRequest(BaseModel):
    prompt: str = Field(..., description="Текст запроса для генерации")
    model: Optional[str] = Field(default="gemini-2.5-flash", description="Модель для генерации")
    temperature: Optional[float] = Field(default=0.7, ge=0.0, le=2.0, description="Температура генерации")
    max_output_tokens: Optional[int] = Field(default=1000, ge=1, le=8192, description="Максимальное количество токенов")

class GenerateResponse(BaseModel):
    generated_text: str
    model_used: str
    success: bool
    tokens_used: Optional[int] = None

class HealthResponse(BaseModel):
    status: str
    message: str
    version: str

class ModelsResponse(BaseModel):
    available_models: list[str]

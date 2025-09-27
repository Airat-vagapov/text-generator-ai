from fastapi import HTTPException, Security, status
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from .config import settings

security = HTTPBearer()


def verify_api_key(credentials: HTTPAuthorizationCredentials = Security(security)):
    """Проверка API ключа"""
    token = credentials.credentials

    if token not in settings.ALLOWED_API_KEYS:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Недействительный API ключ",
            headers={"WWW-Authenticate": "Bearer"},
        )
    return token


# Альтернативный способ через заголовок X-API-Key
from fastapi import Header


def verify_api_key_header(x_api_key: str = Header(None)):
    """Проверка API ключа через заголовок"""
    if not x_api_key:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Отсутствует заголовок X-API-Key",
        )

    if x_api_key not in settings.ALLOWED_API_KEYS:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED, detail="Недействительный API ключ"
        )
    return x_api_key

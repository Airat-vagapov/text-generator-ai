import secrets

def generate_api_key():
    """Генерация нового API ключа"""
    return f"tk-{secrets.token_urlsafe(24)}"

if __name__ == "__main__":
    print("Новый API ключ:", generate_api_key())

import os

class Settings:
    OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "your_key_here")
    REDIS_HOST = "localhost"
    REDIS_PORT = 6379

settings = Settings()
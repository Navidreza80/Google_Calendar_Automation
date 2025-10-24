from pydantic_settings import BaseSettings
from pydantic import AnyHttpUrl

class Settings(BaseSettings):
    # Ollama
    ollama_base_url: AnyHttpUrl = "http://localhost:11434"  # optional default
    ollama_model: str = "llama3.2"

    # Google OAuth
    google_client_id: str
    google_client_secret: str
    google_oauth_redirect_uri: str

    # App
    app_host: str = "0.0.0.0"
    app_port: int = 8000

    # Optional
    log_level: str = "info"

    class Config:
        env_file = ".env.local"
        env_file_encoding = "utf-8"

# Instantiate settings
settings = Settings()

# Helper to get Ollama base URL as string
def get_ollama_base_url() -> str:
    return str(settings.ollama_base_url)

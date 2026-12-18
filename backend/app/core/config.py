from pydantic_settings import BaseSettings, SettingsConfigDict
# Reads configuration from environment variables
# Your custom configuration class

class Settings(BaseSettings):

    # Application settings
    APP_NAME: str = "AgisRag"
    APP_VERSION: str = "0.1.0"
    DEBUG: bool = True

    # API settings
    API_V1_PREFIX: str = "/api/v1"

    # Database settings
    QDRANT_URL: str = "http://localhost:6333"
    QDRANT_API_KEY: str = ""

    # Redis settings
    REDIS_HOST: str = "redis://localhost:6379"

    # LLM settings
    LLM_PROVIDER: str = "ollama"
    OLLAMA_BASE_URL: str = "http://localhost:11434"
    OLLAMA_MODEL: str = "llama3.2:1b"

    # Embedding settings
    EMBEDDING_MODEL: str = "BAAI/bge-small-en-v1.5"

    # Environment configuration
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=True,
        extra="ignore"
    )


# Create one reusable settings object
settings = Settings()
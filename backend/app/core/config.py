from pydantic_settings import BaseSettings, SettingsConfigDict
# Reads configuration from environment variables
# Your custom configuration class

class Settings(BaseSettings):

    # Application settings
    APP_NAME: str = "AgisRAG"
    APP_VERSION: str = "1.0.0"
    DEBUG: bool = True

    # API settings
    API_V1_PREFIX: str = "/api/v1"

    # VECTOR DATABASE CONFIGURATION
    VECTOR_DB: str = "chroma"
    CHROMA_PERSIST_DIRECTORY: str = "./data/chroma"

    # Redis settings
    REDIS_URL: str = "redis://localhost:6379"

    # LLM provider settings
    LLM_PROVIDER: str = "groq"

    # Groq configuration
    GROQ_API_KEY: str = ""
    GROQ_MODEL: str = "openai/gpt-oss-120b"


    # LLM settings
    LLM_PROVIDER: str = "ollama"
    OLLAMA_BASE_URL: str = "http://localhost:11434"
    OLLAMA_MODEL: str = "llama3.2:1b"

    # Embedding settings
    EMBEDDING_MODEL: str = "BAAI/bge-small-en-v1.5"

    # Langfuse observability settings
    LANGFUSE_PUBLIC_KEY: str = ""
    LANGFUSE_SECRET_KEY: str = ""
    LANGFUSE_BASE_URL: str = "https://cloud.langfuse.com"

    # Environment configuration
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=True,
        extra="ignore"
    )


# Create one reusable settings object
settings = Settings()
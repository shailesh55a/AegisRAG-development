from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

# CORS middleware helps configure which frontend origins can access your API

from app.core.config import settings
# 
app = FastAPI(
    title="AegisRAG API",
    description="AI-powered Hybrid RAG and Evaluation Engine",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"], #
    # Allows requests from your React development server
    allow_credentials=True,
    # Allows browser requests to include credentials, such as cookies or authorization-related credentials

    allow_methods=["*"],
    # Allows all HTTP methods, including:
    # - GET – Read information
    # - POST – Send information
    # - PUT – Update information
    # - DELETE – Delete information
    # - PATCH – Partially update information
    allow_headers=["*"],
    # For production, use an explicit list of trusted origins, methods and headers
)

@app.get("/")
def home():
    return { "message": f"Welcome to {settings.APP_NAME} API",
             "status" : "running",
             "version" : settings.APP_VERSION, 
    }

@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "service": settings.APP_NAME,
    }

@app.get("/api/v1/config-check")
def config_check():
    return {
        "project": settings.APP_NAME,
        "llm_provider": settings.LLM_PROVIDER,
        "embedding_model": settings.EMBEDDING_MODEL,
        "developer": "shailesh bahirat",
    }
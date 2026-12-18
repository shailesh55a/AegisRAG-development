from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

# CORS middleware helps configure which frontend origins can access your API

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
    return { "message": "Welcome to AegisRAG API",
             "status" : "running",
             "version" : "1.0.0" 
    }

@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "service": "AegisRAG"
    }

@app.get("/api/v1/info")
def get_info():
    return {
        "project": "AegisRAG",
        "type": "Hybrid RAG Platform",
        "developer": "shailesh bahirat",
        "status": "Development"
    }
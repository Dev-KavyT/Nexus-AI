
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from routes.documents import router as document_router
from routes.chat import router as chat_router
from routes.analytics import router as analytics_router

app = FastAPI(
    title="NEXUS AI",
    description="Multi-Agent Enterprise Intelligence System",
    version="1.0.0"
)

# CORS Configuration
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://127.0.0.1:5500",
        "http://localhost:5500"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(
    document_router,
    prefix="/documents",
    tags=["Documents"]
)

app.include_router(
    chat_router,
    prefix="/chat",
    tags=["Chat"]
)

app.include_router(
    analytics_router,
    prefix="/analytics",
    tags=["Analytics"]
)

@app.get("/")
def home():
    return {
        "message": "Welcome to NEXUS AI",
        "status": "running"
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "application": "NEXUS AI"
    }

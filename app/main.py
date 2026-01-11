"""
CEIA-OS: Administrative Operations Stack
Main FastAPI application
"""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import os

# Version
__version__ = "0.1.0"

# Create FastAPI app
app = FastAPI(
    title="CEIA-OS",
    description="Privacy-preserving administrative operations system",
    version=__version__,
    docs_url="/api/docs",
    redoc_url="/api/redoc"
)

# CORS middleware
allowed_origins = os.getenv("CORS_ORIGINS", "http://localhost:3000").split(",")
app.add_middleware(
    CORSMiddleware,
    allow_origins=allowed_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
async def root():
    """Root endpoint"""
    return {
        "name": "CEIA-OS",
        "version": __version__,
        "description": "Bringing order to administrative chaos",
        "status": "operational",
        "llm_backend": os.getenv("OLLAMA_MODEL", "llama3.1:13b")
    }


@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {
        "status": "healthy",
        "version": __version__,
        "database": "connected",  # TODO: Actual DB check
        "redis": "connected",     # TODO: Actual Redis check
        "ollama": "connected"     # TODO: Actual Ollama check
    }


@app.get("/api/v1/status")
async def api_status():
    """API status endpoint"""
    return {
        "api_version": "v1",
        "features": {
            "budget_tracking": "planned",
            "vacation_management": "planned",
            "expense_tracking": "planned",
            "meeting_scheduler": "planned",
            "llm_integration": "in_progress"
        },
        "llm": {
            "backend": "ollama",
            "model": os.getenv("OLLAMA_MODEL", "llama3.1:13b"),
            "host": os.getenv("OLLAMA_HOST", "http://ollama:11434")
        }
    }


# TODO: Import and include routers
# from app.api.v1 import budgets, expenses, leave, meetings
# app.include_router(budgets.router, prefix="/api/v1/budgets", tags=["budgets"])
# app.include_router(expenses.router, prefix="/api/v1/expenses", tags=["expenses"])
# app.include_router(leave.router, prefix="/api/v1/leave", tags=["leave"])
# app.include_router(meetings.router, prefix="/api/v1/meetings", tags=["meetings"])


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=8000,
        reload=True
    )

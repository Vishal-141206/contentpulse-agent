"""
ContentPulse FastAPI Backend
Autonomous Editorial Intelligence Agent
"""
import os
import sys
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from dotenv import load_dotenv
from datetime import datetime

# Load environment variables
load_dotenv()

# Configure logging
from backend.utils.helpers import configure_logger, create_error_response
log_level = os.getenv("LOG_LEVEL", "INFO")
logger = configure_logger(log_level=log_level)

# Validate critical environment variables at startup
def validate_environment():
    """Validate required environment variables on startup."""
    required_vars = {
        "ANTHROPIC_API_KEY": "Anthropic API key for Claude integration"
    }

    missing_vars = []
    for var, description in required_vars.items():
        if not os.getenv(var):
            missing_vars.append(f"  - {var}: {description}")

    if missing_vars:
        error_msg = "Missing required environment variables:\n" + "\n".join(missing_vars)
        logger.error(error_msg)
        print(f"\n❌ ERROR: {error_msg}")
        print("\nPlease set the missing environment variables in your .env file.")
        sys.exit(1)

    logger.info("✓ All required environment variables are configured")


# Validate on startup
validate_environment()

# Import routes
from backend.routes import agent, dashboard, segments, report, chat

# Create FastAPI app
app = FastAPI(
    title="ContentPulse API",
    description="Autonomous Editorial Intelligence Agent",
    version="1.0.0",
)

# Configure CORS
origins = [
    "http://localhost:5173",
    "http://127.0.0.1:5173",
    "http://localhost:3000",
    "http://127.0.0.1:3000",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routes
app.include_router(agent.router)
app.include_router(dashboard.router)
app.include_router(segments.router)
app.include_router(report.router)
app.include_router(chat.router)


@app.get("/")
async def root():
    """Root endpoint - API information."""
    return {
        "name": "ContentPulse API",
        "description": "Autonomous Editorial Intelligence Agent",
        "version": "1.0.0",
        "timestamp": datetime.now().isoformat(),
        "endpoints": {
            "agent": {
                "description": "Full AI Agent workflow (Observe → Analyze → Reason → Plan → Act)",
                "method": "POST",
                "path": "/agent/run",
            },
            "dashboard": {
                "description": "Dashboard overview with key metrics",
                "method": "GET",
                "path": "/dashboard",
            },
            "segments": {
                "description": "Segmented analysis by topic, format, audience, channel",
                "method": "GET",
                "path": "/segments",
            },
            "report": {
                "description": "Generate comprehensive editorial strategy report",
                "method": "POST",
                "path": "/report",
            },
            "chat": {
                "description": "Conversational Q&A with grounded evidence",
                "method": "POST",
                "path": "/chat",
            },
        }
    }


@app.get("/health")
async def health_check():
    """Health check endpoint."""
    return {
        "status": "healthy",
        "timestamp": datetime.now().isoformat(),
    }


@app.get("/config")
async def get_config():
    """Get API configuration."""
    return {
        "api_version": "1.0.0",
        "environment": os.getenv("ENVIRONMENT", "development"),
        "debug": os.getenv("DEBUG", "false").lower() == "true",
        "timestamp": datetime.now().isoformat(),
    }


@app.exception_handler(HTTPException)
async def http_exception_handler(request, exc):
    """Custom HTTP exception handler."""
    logger.warning(f"HTTP Exception: {exc.status_code} - {exc.detail}")
    return create_error_response(
        error_msg=exc.detail,
        detail=str(exc),
        status_code=exc.status_code
    )


@app.exception_handler(Exception)
async def general_exception_handler(request, exc):
    """General exception handler."""
    logger.error(f"Unhandled exception: {str(exc)}", exc_info=True)
    return create_error_response(
        error_msg="Internal server error",
        detail=str(exc),
        status_code=500
    )


if __name__ == "__main__":
    import uvicorn
    
    host = os.getenv("API_HOST", "127.0.0.1")
    port = int(os.getenv("API_PORT", 8000))
    
    uvicorn.run(
        "backend.app:app",
        host=host,
        port=port,
        reload=True,
    )

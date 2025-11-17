import os
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles

from app.route.router import router as user_route, subscription_router
from tortoise.contrib.fastapi import register_tortoise
from dotenv import load_dotenv

load_dotenv()

app = FastAPI(
    title="FastAPI Google OAuth Authentication",
    description="Google OAuth 2.0 authentication with JWT token authorization",
    version="1.0.0"
)
DB_USER = os.getenv("DB_USER")
DB_PASSWORD = os.getenv("DB_PASSWORD")
DB_HOST = os.getenv("DB_HOST")
DB_PORT = os.getenv("DB_PORT")
DB_NAME = os.getenv("DB_NAME")


database_url = f"postgres://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}"

register_tortoise(
    app,
    db_url=database_url,
    modules={"models": ["app.models.models"]},
    generate_schemas=False,
    add_exception_handlers=True,
)

# CORS Configuration - MUST be added BEFORE routes
# This allows frontend to access backend from different origin
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:3000",      # Frontend dev server
        "http://localhost:8000",      # Same origin
        "http://127.0.0.1:3000",      # Alternative localhost
        "http://127.0.0.1:8000",      # Alternative localhost
        "http://localhost:5500",      # VS Code Live Server default
        "http://127.0.0.1:5500",      # VS Code Live Server alternative
        "*",                          # Allow all origins (development only!)
    ],
    allow_credentials=True,
    allow_methods=["*"],               # Allow all methods (GET, POST, etc.)
    allow_headers=["*"],               # Allow all headers
    expose_headers=["*"],              # Expose all headers
)

# Include API routes
app.include_router(user_route)
app.include_router(subscription_router)

# Health check endpoint
@app.get("/users")
async def list_users():
    from app.models import User
    return await User.all()

# Serve frontend static files
# This allows backend to serve HTML pages that Google redirects to
app.mount("/frontend", StaticFiles(directory="frontend", html=True), name="frontend")


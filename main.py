from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from contextlib import asynccontextmanager

# Import routes
from routes import health, users

# Lifespan context manager for startup/shutdown events
@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup
    print("🚀 Application starting up...")
    yield
    # Shutdown
    print("🛑 Application shutting down...")


# Initialize FastAPI app
app = FastAPI(
    title="FastAPI Boilerplate",
    description="A clean, reusable FastAPI boilerplate for portfolio projects",
    version="1.0.0",
    lifespan=lifespan
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(health.router)
app.include_router(users.router, prefix="/api")

# Root endpoint
@app.get("/")
def root():
    return {
        "message": "Welcome, This is a FastAPI Boilerplate",
        "endpoints": {
            "health": "/health",
            "users": "/api/users"
        }
        
    }


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)

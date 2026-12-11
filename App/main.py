from fastapi import FastAPI
from contextlib import asynccontextmanager

# Application lifecycle
@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup operations go here
    print("MEDIQUEST backend starting...")

    yield

    # Shutdown operations go here
    print("MEDIQUEST backend shutting down...")

# Create application
app = FastAPI(
    title="MEDIQUEST API",
    description="Healthcare management and medical intelligence platform",
    version="1.0.0",
    lifespan=lifespan,
)

# Root endpoint
@app.get("/")
async def root():
    return {
        "message": "Welcome to MEDIQUEST API",
        "status": "running"
    }
# Health check
@app.get("/health")
async def health_check():
    return {
        "status": "healthy"
    }
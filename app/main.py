from fastapi import FastAPI
from contextlib import asynccontextmanager
from app.core.config import Config
from app.api.endpoints import tasks
from app.core.database import engine, Base
from app.models.task import Task

@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup: create database tables
    Base.metadata.create_all(bind=engine)
    print("✅ Database tables created successfully!")
    yield
    # Shutdown: cleanup if needed

app = FastAPI(
    title="Todo List API",
    description="A comprehensive Todo List API with FastAPI and PostgreSQL",
    version="1.0.0",
    lifespan=lifespan
)

# Include routers
app.include_router(
    tasks.router,
    prefix="/api/v1",
    tags=["tasks"]
)

@app.get("/")
async def root():
    return {"message": "Welcome to Todo List API", "version": "1.0.0"}

@app.get("/health")
async def health_check():
    return {"status": "healthy"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
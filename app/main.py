from fastapi import FastAPI
from app.core.config import settings
from contextlib import asynccontextmanager
from app.database.init_db import init_db

@asynccontextmanager
async def lifespan(app:FastAPI):
    await init_db()
    yield

def create_app() -> FastAPI:    
    app = FastAPI(
    title=settings.APP_NAME,
    version=settings.APP_VERSION,
    lifespan=lifespan
    )
    
    @app.get("/health")
    async def health():
        return{"status":"ok"}
    
    return app



app = create_app()
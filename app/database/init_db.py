from sqlmodel import SQLModel
from app.database.session import engine
from app.categories.models import Category

async def init_db():
    async with engine.begin() as conn:
        await conn.run_sync(SQLModel.metadata.create_all)
from sqlalchemy.ext.asyncio import create_async_engine,AsyncSession,async_sessionmaker


from app.core.config import settings

engine = create_async_engine(
    settings.DATABASE_URL,
    echo = settings.DEBUG
)    

session_factory = async_sessionmaker(
    bind = engine,
    expire_on_commit = False,
    class_ = AsyncSession
)

from collections.abc import AsyncGenerator
from .session import session_factory

async def get_session() -> AsyncGenerator:
    async with session_factory() as session:
        yield session
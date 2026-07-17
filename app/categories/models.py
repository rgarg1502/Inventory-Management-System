from sqlmodel import Field
from app.database.base import BaseModel

class Category(BaseModel, table=True):
    __tablename__ = "categories"

    name: str = Field(index=True, unique=True)
    description: str | None = None
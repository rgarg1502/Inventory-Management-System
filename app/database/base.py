from sqlmodel import SQLModel
from .mixins import IDMixin,TimestampMixin,ActiveMixin

class BaseModel(IDMixin,TimestampMixin,ActiveMixin,SQLModel):
    pass
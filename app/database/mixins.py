from sqlmodel import  Field,SQLModel
from datetime import datetime,UTC
from sqlalchemy import Boolean, DateTime, Column


class IDMixin(SQLModel):
    id:int | None = Field(default=None, primary_key=True)


class TimestampMixin(SQLModel):
    created_at:datetime = Field(
        default_factory=lambda: datetime.now(UTC), sa_column=Column(DateTime(timezone=True), nullable=False)
    )
    updated_at:datetime = Field(
        default_factory=lambda: datetime.now(UTC),
        sa_column=Column(DateTime(timezone=True), nullable=False,
        onupdate=lambda:datetime.now(UTC))
        )

class ActiveMixin(SQLModel):
    is_active:bool = Field(
        default=True,
        sa_column=Column(Boolean, nullable=False
        ))
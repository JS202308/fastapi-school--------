from typing import Optional, List, Text

from sqlalchemy import String, ForeignKey, Integer
from sqlalchemy.orm import declarative_base, Mapped, mapped_column, relationship
from sqlalchemy.ext.asyncio import async_sessionmaker, create_async_engine 

from config import settings

Base = declarative_base()
engine = create_async_engine(settings.sqlalchemy_uri, echo=True)
Session = async_sessionmaker(bind=engine, expire_on_commit=False)


class Animal(Base):
    __tablename__ = "animals"  

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(50))
    age:  Mapped[int] = mapped_column (Integer())
    adopted: Mapped[bool] = mapped_column(default=False)
    health_status: Mapped[str] = mapped_column(String(20), default="healthy")

class Task(Base):
    __tablename__ = "tasks"

    id: Mapped[int] = mapped_column(primary_key=True)
    title: Mapped[str] = mapped_column(String(100))
    completed: Mapped[bool] = mapped_column(default=False)

async def create_db():
    async with engine.connect() as conn:
        await conn.run_sync(Base.metadata.drop_all)
        await conn.run_sync (Base.metadata.create_all)

async def get_db():
    async with Session() as session:
        yield session
from typing import Optional, List

from pydantic import BaseModel, Field


class AnimalResponse(BaseModel):
    id: int
    name: str
    age: int
    adopted: bool
    health_status: str



class TaskResponse(BaseModel):
    id: int
    title: str
    completed: bool


class AnimalCreate(BaseModel):
    name: str
    age: int
    adopted: bool = False
    health_status: str = "healthy"
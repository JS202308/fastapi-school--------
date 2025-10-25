import asyncio
from typing import Optional, List, Annotated

from fastapi import FastAPI, status, HTTPException, Path, Depends, Query
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, or_
import uvicorn



from models import get_db, create_db, Animal, Task
from pydantic_models import AnimalResponse, TaskResponse, AnimalCreate



app = FastAPI()

@app.post("/animals/", response_model=AnimalResponse)
async def add_animal(
    animal: AnimalCreate,
    db: Annotated[AsyncSession, Depends(get_db)]
):
    if animal.age < 0:
        raise HTTPException(status_code=400, detail="Вік не може бути від’ємним")

    new_animal = Animal(**animal.model_dump())
    db.add(new_animal)
    await db.commit()
    await db.refresh(new_animal)
    return new_animal

@app.get("/animals/{animal_id}", response_model=AnimalResponse)
async def get_animal(
    animal_id: int,
    db: Annotated[AsyncSession, Depends(get_db)]
):
    result = await db.get(Animal, animal_id)
    if not result:
        raise HTTPException(status_code=404, detail="Тварину не знайдено")

    if result.age < 0:
        raise HTTPException(status_code=400, detail="Вік не може бути від’ємним")

    return result

import logging
logger = logging.getLogger("tasks")

@app.get("/tasks/{task_id}", response_model=TaskResponse)
async def get_task(
    task_id: int,
    db: Annotated[AsyncSession, Depends(get_db)]
):
    if task_id > 1000:
        logger.error(f"Невірний task_id: {task_id}")
        raise HTTPException(status_code=422, detail="task_id не може бути більшим за 1000")

    task = await db.get(Task, task_id)
    if not task:
        logger.error(f"Задачу з id={task_id} не знайдено")
        raise HTTPException(status_code=404, detail="Задачу не знайдено")

    return task




if __name__ == "__main__":
    # asyncio.run(create_db())
    uvicorn.run("main:app", reload=True)
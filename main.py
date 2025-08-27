import asyncio
import time

from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()


class Person(BaseModel):
    name: str | None = None
    age: int


@app.get(
    "/person",
    description="Get Hello World",
    response_model=Person
)
def get_person():
    return Person(name='Nikita', age=21)


@app.post("/person", response_model=Person, response_model_exclude_none=True)
def create_person(person: Person):
    return person
from fastapi import FastAPI, HTTPException, status, Body
from pydantic import BaseModel
from typing import Annotated


app = FastAPI()


tasks = [{
        "id":1,
        "title": "Solve 5 DSA Questions",
        "done": True
    },
    {
       "id":2,
        "title": "Buy Clothes",
        "done": False 
    },
    {
       "id":3,
        "title": "Drink 2 Litres Water",
        "done": True
    }]

class Task(BaseModel):
    title: str 


@app.get("/")
async def root():
    """
    Get the root endpoint.
    Returns:
        dict: A dictionary containing the name, version, and available endpoints of the API.
    """
    return {"name": "Task API", "version": "1.0", "endpoints": ["/tasks"]}


@app.get("/health")
async def health():
    """
    Get the health status of the API.
    Returns:
        dict: A dictionary containing the health status of the API.
    """
    return {"status": "ok"}


@app.get("/tasks")
async def get_list():
    """
    Get the list of all tasks.
    Returns:
        list: A list of all tasks.
    """
    return [task for task in tasks]


@app.get("/tasks/{id}")
async def get_task(id: int):
    """
    Get a specific task by its ID.
    Args:
        id (int): The ID of the task to retrieve.
    Returns:
        dict: The task with the specified ID."""
    for task in tasks:
        if task["id"] == id:
            return task

    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail=f"Task {id} not found"
    )
    

@app.post("/tasks", status_code=status.HTTP_201_CREATED)
async def create_task(task: Annotated[Task, Body()]):
    """ Create a new task.
    Args:
        task (Task): The task to be created.
    Returns:
        dict: The created task.
    """
    n = len(tasks)
    if not task.title:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Title is empty")
        
    tasks.append({"title": task.title, "id": n+1, "done": False})
    return tasks[n]
         
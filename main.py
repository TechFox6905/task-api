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

class TaskUpdate(BaseModel):
    title: str
    done: bool


def find_task(id: int):
    for task in tasks:
        if task["id"] == id:
            return task

    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail=f"Task {id} not found"
    )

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
    task = find_task(id)
    return task
    

@app.post("/tasks", status_code=status.HTTP_201_CREATED)
async def create_task(task: Annotated[Task, Body()]):
    """ Create a new task.
    Args:
        task (Task): The task to be created.
    Returns:
        dict: The created task.
    """
    n = len(tasks)
    if not task.title.strip():
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Title is empty")
        
    tasks.append({"title": task.title, "id": n+1, "done": False})
    return tasks[n]
         

@app.put("/tasks/{id}")
async def update_task(id: int, body: Annotated[TaskUpdate, Body()]):
    task = find_task(id)
    if not body.title.strip() and not body.done:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Request body cannot be empty")
    
    if body.title is not None:
        if not body.title.strip():
            raise HTTPException(
                status_code=400,
                detail="Title cannot be empty"
            )
        task["title"] = body.title
    
    if body.done is not None:
        task["done"] = body.done

    return task

@app.delete("/tasks/{id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_task(id: int):
    task = find_task(id)
    tasks.remove(task)
from fastapi import FastAPI, HTTPException, status, Body
from pydantic import BaseModel
from typing import Annotated, Optional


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
    title: Optional[str] = None
    done: Optional[bool] = None


def find_task(id: int):
    for task in tasks:
        if task["id"] == id:
            return task

    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        content={"error": f"Task {id} not found"}
    )


@app.get(
    "/",
    summary="API Information",
    description="Returns the API name, version and available endpoints."
)
async def root():
    return {"name": "Task API", "version": "1.0", "endpoints": ["/tasks"]}


@app.get(
    "/health",
    summary="Get the health status of the API.",
    description="""
    Returns:
        dict: A dictionary containing the health status of the API.
    """)
async def health():
    return {"status": "ok"}


@app.get(
    "/tasks",
    summary="Get all tasks",
    description="""
    Returns:
        list: A list of all tasks.
    """
)
async def get_list():
    return [task for task in tasks]


@app.get(
    "/tasks/{id}",
    summary="Get a specific task by its ID.",
    description="""
    Args:
        id (int): The ID of the task to retrieve.
    Returns:
        dict: The task with the specified ID.""")
async def get_task(id: int):
    task = find_task(id)
    return task
    

@app.post(
    "/tasks", 
    status_code=status.HTTP_201_CREATED,
    summary="Create a new task.",
    description=""" 
    Args:
        task (Task): The task to be created.
    Returns:
        dict: The created task.
    """)
async def create_task(task: Annotated[Task, Body()]):
    n = len(tasks)
    if not task.title.strip():
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Title is empty")
        
    tasks.append({"title": task.title, "id": n+1, "done": False})
    return tasks[n]
         

@app.put(
    "/tasks/{id}",
    summary="Update a task",
    description="""
    Args:
        id (int): The ID of the task to retrieve.
        body (Task): The task to be created.
    Returns:
        dict: The updated task.
    """)
async def update_task(id: int, body: Annotated[TaskUpdate, Body()]):
    task = find_task(id)
    if body.title is None and body.done is None:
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


@app.delete(
    "/tasks/{id}", 
    status_code=status.HTTP_204_NO_CONTENT,
    summary="Delete a task",
    description="""
    Args:
        id (int): The ID of the task to retrieve.
    """
    )
async def delete_task(id: int):
    task = find_task(id)
    tasks.remove(task)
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
        detail=f"Task {id} not found"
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
    summary="Get all tasks with filtering, searching, sorting, and pagination",
    description="""
    Retrieves the list of tasks with optional query parameters.

    Query Parameters:
    - id (int): The ID of the task to retrieve.
    - done (bool): Filter tasks by completion status.
    - search (str): Search tasks by title (case-insensitive).
    - limit (int): Maximum number of tasks to return.
    - offset (int): Number of tasks to skip for pagination.
    - sort (str): Sort tasks by ID ("asc" or "desc").

    Returns:
        list: A list of tasks matching the specified criteria.
    """
)
async def get_list(
    id: int,
    done: Optional[bool] = None,
    search: Optional[str] = None,
    limit: Optional[int] = None,
    sort: Optional[str] = None,
    offset: int = 0
):
    result = tasks

    # Validate pagination
    if limit is not None and limit <= 0:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="limit must be greater than 0"
        )

    if offset < 0:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="offset cannot be negative"
        )

    # Validate sorting
    if sort is not None and sort not in ("asc", "desc"):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="sort must be either 'asc' or 'desc'"
        )

    # Filter by completion status
    if done is not None:
        result = [task for task in result if task["done"] == done]

        if not result:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"No tasks found with done={done}"
            )

    # Search by title
    if search:
        result = [
            task for task in result
            if search.lower() in task["title"].lower()
        ]

        if not result:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"No tasks found matching '{search}'"
            )

    # Sort
    if sort == "asc":
        result = sorted(result, key=lambda x: x["id"])
    elif sort == "desc":
        result = sorted(result, key=lambda x: x["id"], reverse=True)

    # Pagination
    if limit is not None:
        result = result[offset:offset + limit]
    else:
        result = result[offset:]

    return result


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


@app.get(
    "/stats",
    summary="Get task statistics",
    description="""
    Returns summary statistics for all tasks.

    The response includes:
    - total: Total number of tasks.
    - done: Number of completed tasks.
    - open: Number of pending tasks.

    Returns:
        dict: Task statistics.
    """
)
async def get_stats():
    total = len(tasks)
    done = sum(task["done"] for task in tasks)

    return {
        "total": total,
        "done": done,
        "open": total - done
    }
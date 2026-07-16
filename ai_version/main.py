"""
Task Management API
--------------------
A simple RESTful API built with FastAPI to manage tasks stored in-memory.

Run locally with:
    pip install fastapi uvicorn --break-system-packages
    uvicorn main:app --reload

Then open http://127.0.0.1:8000/docs for the interactive Swagger UI.
"""

from enum import Enum
from typing import List, Optional

from fastapi import FastAPI, HTTPException, Query, status
from fastapi.responses import JSONResponse
from pydantic import BaseModel, Field, field_validator

# --------------------------------------------------------------------------
# App initialization
# --------------------------------------------------------------------------
app = FastAPI(
    title="Task Management API",
    description="A simple in-memory RESTful API for managing tasks.",
    version="1.0.0",
)

# --------------------------------------------------------------------------
# In-memory "database"
# --------------------------------------------------------------------------
# tasks_db holds all tasks. next_id keeps track of the next available ID so
# that IDs are unique and monotonically increasing, even after deletions.
tasks_db: List[dict] = [{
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
next_id: int = 4


# --------------------------------------------------------------------------
# Pydantic models
# --------------------------------------------------------------------------
class Task(BaseModel):
    """Full representation of a task, as returned by the API."""
    id: int
    title: str
    done: bool


class TaskCreate(BaseModel):
    """Payload for creating a new task. Only a title is required."""
    title: str = Field(..., description="The title of the task")

    @field_validator("title")
    @classmethod
    def title_must_not_be_empty(cls, v: str) -> str:
        if v is None or v.strip() == "":
            raise ValueError("title must not be empty")
        return v


class TaskUpdate(BaseModel):
    """
    Payload for updating an existing task.
    Both fields are optional so a client can update just one of them,
    but at least one must be provided (checked in the endpoint logic).
    """
    title: Optional[str] = Field(None, description="New title for the task")
    done: Optional[bool] = Field(None, description="New completion status")

    @field_validator("title")
    @classmethod
    def title_must_not_be_empty_if_present(cls, v: Optional[str]) -> Optional[str]:
        # Only validate if the client actually provided a title field.
        if v is not None and v.strip() == "":
            raise ValueError("title must not be empty")
        return v


class SortOrder(str, Enum):
    """Allowed values for the `sort` query parameter on GET /tasks."""
    asc = "asc"
    desc = "desc"


# --------------------------------------------------------------------------
# Helper functions
# --------------------------------------------------------------------------
def find_task_or_404(task_id: int) -> dict:
    """Look up a task by ID, or raise a 404 HTTPException if not found."""
    for task in tasks_db:
        if task["id"] == task_id:
            return task
    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail=f"Task with id {task_id} not found",
    )


# --------------------------------------------------------------------------
# Root & health endpoints
# --------------------------------------------------------------------------
@app.get(
    "/",
    summary="API info",
    description="Returns the API name, version, and a list of available endpoints.",
    tags=["Meta"],
)
def read_root():
    return {
        "name": "Task Management API",
        "version": app.version,
        "endpoints": {
            "GET /": "API info",
            "GET /health": "Health check",
            "GET /tasks": "List tasks (supports done, search, limit, offset, sort)",
            "GET /tasks/{id}": "Get a single task by ID",
            "POST /tasks": "Create a new task",
            "PUT /tasks/{id}": "Update an existing task",
            "DELETE /tasks/{id}": "Delete a task",
            "GET /stats": "Task statistics",
        },
    }


@app.get(
    "/health",
    summary="Health check",
    description="Simple liveness check endpoint used to verify the API is running.",
    tags=["Meta"],
)
def health_check():
    return {"status": "ok"}


# --------------------------------------------------------------------------
# Task endpoints
# --------------------------------------------------------------------------
@app.get(
    "/tasks",
    response_model=List[Task],
    summary="List tasks",
    description=(
        "Returns all tasks. Supports optional filtering by completion status "
        "(`done`), case-insensitive title search (`search`), pagination "
        "(`limit`, `offset`), and sorting by id (`sort`)."
    ),
    tags=["Tasks"],
)
def list_tasks(
    done: Optional[bool] = Query(None, description="Filter by completion status"),
    search: Optional[str] = Query(None, description="Case-insensitive search by title"),
    limit: Optional[int] = Query(None, ge=0, description="Maximum number of tasks to return"),
    offset: int = Query(0, ge=0, description="Number of tasks to skip before collecting results"),
    sort: Optional[SortOrder] = Query(None, description="Sort by id: 'asc' or 'desc'"),
):
    result = list(tasks_db)

    # Filter by completion status.
    if done is not None:
        result = [t for t in result if t["done"] == done]

    # Case-insensitive substring search on the title.
    if search:
        needle = search.lower()
        result = [t for t in result if needle in t["title"].lower()]

    # Sort by id, ascending or descending.
    if sort is not None:
        result = sorted(result, key=lambda t: t["id"], reverse=(sort == SortOrder.desc))

    # Pagination: skip `offset` items, then take up to `limit` items.
    result = result[offset:]
    if limit is not None:
        result = result[:limit]

    return result


@app.get(
    "/tasks/{task_id}",
    response_model=Task,
    summary="Get a task",
    description="Returns a single task by its ID. Returns 404 if no task with that ID exists.",
    tags=["Tasks"],
)
def get_task(task_id: int):
    return find_task_or_404(task_id)


@app.post(
    "/tasks",
    response_model=Task,
    status_code=status.HTTP_201_CREATED,
    summary="Create a task",
    description=(
        "Creates a new task from a JSON body containing a `title`. "
        "The title must be present and non-empty. The new task is assigned "
        "the next available ID and `done` is set to false."
    ),
    tags=["Tasks"],
)
def create_task(task_in: TaskCreate):
    global next_id
    new_task = {"id": next_id, "title": task_in.title, "done": False}
    tasks_db.append(new_task)
    next_id += 1
    return new_task


@app.put(
    "/tasks/{task_id}",
    response_model=Task,
    summary="Update a task",
    description=(
        "Updates the title and/or done status of an existing task. "
        "Returns 400 if the request body is empty or the provided title is empty, "
        "and 404 if the task does not exist."
    ),
    tags=["Tasks"],
)
def update_task(task_id: int, task_update: TaskUpdate):
    # model_dump(exclude_unset=True) tells us which fields the client actually
    # sent, as opposed to fields that are simply defaulting to None.
    update_data = task_update.model_dump(exclude_unset=True)

    if not update_data:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Request body must not be empty",
        )

    # If a title was provided, double check it's not just whitespace.
    # (Pydantic validator already catches this, but we guard again for safety
    # in case title is explicitly sent as an empty string.)
    if "title" in update_data and update_data["title"].strip() == "":
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="title must not be empty",
        )

    task = find_task_or_404(task_id)

    if "title" in update_data:
        task["title"] = update_data["title"]
    if "done" in update_data:
        task["done"] = update_data["done"]

    return task


@app.delete(
    "/tasks/{task_id}",
    status_code=status.HTTP_204_NO_CONTENT,
    summary="Delete a task",
    description="Deletes a task by ID. Returns 204 on success, or 404 if the task does not exist.",
    tags=["Tasks"],
)
def delete_task(task_id: int):
    task = find_task_or_404(task_id)
    tasks_db.remove(task)
    # 204 No Content responses must not return a body.
    return None


# --------------------------------------------------------------------------
# Stats endpoint
# --------------------------------------------------------------------------
@app.get(
    "/stats",
    summary="Task statistics",
    description="Returns the total number of tasks, how many are completed, and how many are open.",
    tags=["Meta"],
)
def get_stats():
    total = len(tasks_db)
    completed = sum(1 for t in tasks_db if t["done"])
    open_tasks = total - completed
    return {
        "total": total,
        "completed": completed,
        "open": open_tasks,
    }


# --------------------------------------------------------------------------
# Custom 404 handler for HTTPException so errors always come back as
# consistent JSON: {"error": "..."}
# --------------------------------------------------------------------------
@app.exception_handler(HTTPException)
async def http_exception_handler(request, exc: HTTPException):
    return JSONResponse(
        status_code=exc.status_code,
        content={"error": exc.detail},
    )
# Task API

A simple RESTful Task Management API built using **FastAPI**. This project demonstrates CRUD (Create, Read, Update, Delete) operations on an in-memory list of tasks without using a database.

## Features

* Create, Read, Update, and Delete tasks
* Input validation
* Proper HTTP status codes
* Interactive Swagger UI documentation
* In-memory storage (no database)

---

## Tech Stack

* Python 3.x
* FastAPI
* Pydantic
* Uvicorn

---

## Installation

### Clone the repository

```bash
git clone https://github.com/TechFox6905/task-api.git
cd task-api
```

### Install dependencies

```bash
pip install fastapi uvicorn
```

### Run the server

```bash
uvicorn main:app --reload
```

The API will start at:

```
http://localhost:8000
```

Swagger UI:

```
http://localhost:8000/docs
```

---

## API Endpoints

| Method | Endpoint      | Description       |
| ------ | ------------- | ----------------- |
| GET    | `/`           | API information   |
| GET    | `/health`     | Health check      |
| GET    | `/tasks`      | Get all tasks     |
| GET    | `/tasks/{id}` | Get a task by ID  |
| POST   | `/tasks`      | Create a new task |
| PUT    | `/tasks/{id}` | Update a task     |
| DELETE | `/tasks/{id}` | Delete a task     |

---

## Example cURL Commands

### Get all tasks

```bash
curl -i http://localhost:8000/tasks
```

### Create a task

```bash
curl -i -X POST http://localhost:8000/tasks \
-H "Content-Type: application/json" \
-d "{\"title\":\"Buy milk\"}"
```

### Update a task

```bash
curl -i -X PUT http://localhost:8000/tasks/1 \
-H "Content-Type: application/json" \
-d "{\"title\":\"Buy bread\",\"done\":true}"
```

### Delete a task

```bash
curl -i -X DELETE http://localhost:8000/tasks/1
```

---

## Example Response

```http
HTTP/1.1 201 Created

{
    "id": 4,
    "title": "Buy milk",
    "done": false
}
```

---

## HTTP Status Codes

| Status Code | Meaning                       |
| ----------- | ----------------------------- |
| 200         | Request successful            |
| 201         | Resource created              |
| 204         | Resource deleted successfully |
| 400         | Invalid request body          |
| 404         | Task not found                |

---

## Swagger UI

FastAPI automatically generates interactive API documentation.

Open:

```
http://localhost:8000/docs
```

You can test every endpoint using the **Try it out** button

### Screenshot


Below is the Swagger UI for this project:

![Swagger UI](docs/swagger-ui.png)

---

## Project Structure

```
task-api/
│
├── main.py
├── README.md
└── docs/
    └── swagger-ui.png
```

---


# AI vs Me

## AI Prompt

```
Build a RESTful Task Management API using Python and FastAPI.
Requirements:

* Store tasks in an in-memory list (no database or files).
* Each task should have:
   * id (integer)
   * title (string)
   * done (boolean)
Implement the following endpoints:

1. GET /
   * Returns the API name, version, and available endpoints.
2. GET /health
   * Returns {"status": "ok"}.
3. GET /tasks
   * Returns all tasks.
   * Support optional query parameters:
      * done (filter by completion status)
      * search (case-insensitive search by title)
      * limit and offset (pagination)
      * sort (asc or desc by id)
4. GET /tasks/{id}
   * Returns a task by ID.
   * Return 404 with a JSON error if the task is not found.
5. POST /tasks
   * Accepts a JSON body containing a title.
   * Validate that the title is present and not empty.
   * Assign the next available ID.
   * Set done to false.
   * Return the created task with HTTP 201.
6. PUT /tasks/{id}
   * Allow updating the title and/or done fields.
   * Return 400 for an empty request body.
   * Return 400 if the provided title is empty.
   * Return 404 if the task does not exist.
7. DELETE /tasks/{id}
   * Delete a task by ID.
   * Return HTTP 204 on success.
   * Return 404 if the task does not exist.
8. GET /stats
   * Return:
      * total tasks
      * completed tasks
      * open tasks
Additional requirements:

* Use Pydantic models for request validation.
* Add summary and description to every endpoint for Swagger UI.
* Use appropriate HTTP status codes.
* Keep the project in a single FastAPI file.
* Include comments explaining important sections of the code.
```

---

## What the AI did better

1. **Used Pydantic validators** (`field_validator`) to validate task titles instead of checking them manually inside the endpoints, resulting in cleaner and more reusable code.

2. **Used FastAPI features** such as `Query()` constraints and `Enum` for query parameter validation, allowing invalid inputs to be rejected automatically.

3. **Added response models (`response_model`)** for endpoints, improving Swagger documentation, response validation, and API consistency.

---

## What the AI got wrong or implemented differently

1. The AI used a **custom exception handler** that returned errors as:

```json
{
  "error": "Task with id 100 not found"
}
```

whereas my implementation used FastAPI's default:

```json
{
  "detail": "Task 100 not found"
}
```

2. The AI's root endpoint listed every available endpoint with descriptions, while my implementation only returned the API name, version, and the `/tasks` endpoint.

---



## Notes

* Tasks are stored in memory.
* Restarting the server resets all data.
* No external database or file storage is used.

---

## Author

**Your Name**

GitHub: https://github.com/TechFox6905

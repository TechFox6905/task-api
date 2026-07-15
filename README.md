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

## Notes

* Tasks are stored in memory.
* Restarting the server resets all data.
* No external database or file storage is used.

---

## Author

**Your Name**

GitHub: https://github.com/TechFox6905

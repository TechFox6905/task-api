# Task API

A simple REST API built with **FastAPI** to learn the fundamentals of backend development and CRUD (Create, Read, Update, Delete) operations.

> **Status:** 🚧 In Progress

---

## Assignment Progress

| Stage | Description | Status |
|-------|-------------|--------|
| Stage 0 | Hello Server | ✅ Completed |
| Stage 1 | Root & Health Endpoints | ⬜ Not Started |
| Stage 2 | Read Tasks | ⬜ Not Started |
| Stage 3 | Create Tasks | ⬜ Not Started |
| Stage 4 | Update & Delete Tasks | ⬜ Not Started |
| Stage 5 | Swagger UI | ⬜ Not Started |
| Stage 6 | Publish to GitHub | ⬜ Not Started |
| Stage 7 | AI Rematch (Bonus) | ⬜ Not Started |

---

## Tech Stack

- Python 3.10+
- FastAPI
- Uvicorn
- uv (Package Manager)

---

## Project Setup

### Initialize Project

```bash
uv init
```

### Install Dependencies

```bash
uv add fastapi uvicorn
```

---

## Run the Development Server

```bash
uv run uvicorn main:app --reload
```

Server:

```
http://localhost:8000
```

Interactive API Docs:

```
http://localhost:8000/docs
```

Alternative Docs:

```
http://localhost:8000/redoc
```

---

## Project Structure

```
task-api/
├── .venv/
├── main.py
├── pyproject.toml
├── uv.lock
└── README.md
```

---

## Progress Log

### ✅ Stage 0 — Hello Server

**Goal**

- Set up FastAPI project
- Start development server
- Verify server is running

**Completed**

- [x] Initialized project using `uv`
- [x] Installed FastAPI
- [x] Installed Uvicorn
- [x] Started development server
- [x] Opened application in browser

**Command Used**

```bash
uv run uvicorn main:app --reload
```

---

## Useful Commands

### Start Server

```bash
uv run uvicorn main:app --reload
```

### Install a Package

```bash
uv add <package-name>
```

### Sync Dependencies

```bash
uv sync
```

### Show Installed Packages

```bash
uv pip list
```

---

## Testing

Example request:

```bash
curl -i http://localhost:8000/
```

---

## Notes

- Data will be stored in memory only.
- No database will be used.
- Swagger UI will be available automatically through FastAPI.
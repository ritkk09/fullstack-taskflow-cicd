# TaskFlow — Full-Stack Task Management Platform with Automated CI/CD

![Python](https://img.shields.io/badge/Python-3.12-3776AB?logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-REST%20API-009688?logo=fastapi&logoColor=white)
![JavaScript](https://img.shields.io/badge/JavaScript-Kanban%20UI-F7DF1E?logo=javascript&logoColor=black)
![Docker](https://img.shields.io/badge/Docker-Multi--Stage%20Build-2496ED?logo=docker&logoColor=white)
![GitHub Actions](https://img.shields.io/badge/GitHub%20Actions-CI%2FCD-2088FF?logo=githubactions&logoColor=white)
![Pytest](https://img.shields.io/badge/Pytest-Automated%20Tests-0A9EDC?logo=pytest&logoColor=white)

## Overview
**TaskFlow** is a production-structured, single-port Full-Stack Kanban application built with **FastAPI**, **SQLite**, and a responsive **HTML/CSS/JavaScript** frontend, packaged with a multi-stage **Docker** build and an automated **GitHub Actions** CI/CD pipeline (`pytest`, `flake8`, and Docker build validation).

---

## System & CI/CD Architecture
![TaskFlow Architecture](images/architecture_diagram.png)

---

## API Endpoints
| Method | Endpoint | Description | Status Codes |
|---|---|---|---|
| `GET` | `/` | Serves the interactive Kanban UI | `200` |
| `GET` | `/health` | Health check & SQLite connectivity probe | `200` |
| `GET` | `/api/tasks` | List tasks (optional `?status=` & `?priority=` filters) | `200` |
| `POST` | `/api/tasks` | Create a new task with Pydantic validation | `201`, `422` |
| `GET` | `/api/tasks/{task_id}` | Fetch a single task by ID | `200`, `404` |
| `PATCH` | `/api/tasks/{task_id}` | Update task fields or move Kanban stage | `200`, `404` |
| `DELETE` | `/api/tasks/{task_id}` | Delete a task by ID | `200`, `404` |

---

## Project Structure
```text
01_FullStack_TaskFlow_CICD/
├── .github/workflows/
│   └── ci-cd.yml                 # Pytest + Flake8 + Docker Build CI pipeline
├── backend/
│   ├── main.py                   # FastAPI app, SQLite persistence & static serving
│   ├── test_main.py              # Pytest API integration tests
│   └── requirements.txt
├── frontend/
│   ├── index.html                # Kanban dashboard UI
│   ├── style.css                 # Responsive styling
│   └── app.js                    # Fetch API client
├── images/
│   └── architecture_diagram.png  # 300-DPI System & CI/CD diagram
├── Dockerfile                    # Multi-stage python:3.12-slim image
├── .dockerignore
├── docker-compose.yml
├── generate_diagram.py
└── README.md
```

---

## Run Locally & with Docker

### Local Python Setup
```bash
pip install -r backend/requirements.txt
uvicorn backend.main:app --reload --port 8000
```
Open `http://localhost:8000` in your browser (interactive Swagger docs at `http://localhost:8000/docs`).

### Run Automated Tests & Linting
```bash
pytest backend/test_main.py -v
flake8 backend/ --max-line-length=105
```

### Run with Docker Compose
```bash
docker compose up --build -d
```

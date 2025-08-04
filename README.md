# 🧠 Graph Pathfinding API (Django + Celery + DRF)

This is a simple graph API built with **Django**, **Django REST Framework**, **Celery**, and **Redis** that allows you to:

- Create nodes
- Connect nodes with directed edges
- Find paths between nodes using a strategy-based pathfinding engine
- Use **Celery** for async slow pathfinding simulation

---

## ⚙️ Tech Stack

- Python 3.11
- Django 4.2+
- Django REST Framework
- Celery 5
- Redis (as broker & result backend)
- Docker + Docker Compose

---

## 🚀 Features

- ✅ **RESTful API** with DRF
- 🧠 **Strategy Pattern** for pluggable pathfinding algorithms
- ⏱️ Async task processing with Celery (5s delay simulation)
- 🐳 Fully **Dockerized**
- ✅ Tests for core functionality

---

## 📦 Installation (Docker)

### 1. Clone the Repo

```bash
git clone https://github.com/elmarzouki/dj-nodes-api.git
cd dj-nodes-api
```

### 2. Build & Run with Docker

```bash
docker-compose up --build
```

### 3. Run Migrations
```bash
docker-compose exec web python manage.py makemigrations
docker-compose exec web python manage.py migrate
```

### 🧪 Running Tests
```bash
docker-compose exec web python manage.py test
```

### 📬 API Endpoints
Base URL: http://localhost:8000/api/v1/

### 1. Create Node
```http
POST /api/v1/nodes/
{
  "name": "A"
}
```

### 2. Connect Nodes
```http
POST /api/v1/connect/
{
  "FromNode": "A",
  "ToNode": "B"
}
```
### 3. Find Path (Sync)
```http
POST /api/v1/find-path/
{
  "FromNode": "A",
  "ToNode": "C"
}
```
Response:
```json
{
  "path": ["A", "B", "C"]
}
```

### 4. Find Path (Async with Celery)
```http
POST /api/v1/slow-find-path/
{
  "FromNode": "A",
  "ToNode": "C"
}
```
Response:
```json
{
  "task_id": "abc123"
}
```

### 5. Get Slow Path Result
```http
GET /api/v1/get-slow-path/?task_id=abc123
```
Response:
```json
{
  "status": "SUCCESS",
  "path": ["A", "B", "C"]
}
```
or if still pending:

```json
{
  "status": "PENDING"
}
```

## 🔍 Pathfinding Design
This project uses the Strategy Design Pattern for pathfinding. Currently implemented:
- BFSStrategy: Breadth-First Search (used by default)

Easily extendable with:
- DFSStrategy
- DijkstraStrategy
- AStarStrategy
- Custom heuristics

## 🗺️ Project Structure Highlights
```
nodes/
├── pathfinding/
│   ├── context.py      # PathFinder with strategy injection
│   └── strategy.py     # BFSStrategy (and more)
├── tasks.py            # Celery task
├── views.py            # DRF views
```

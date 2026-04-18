# Task Manager

A lightweight personal task management web app built with Flask and vanilla JavaScript. Data is persisted locally to a JSON file — no database required.

This project is a software-engineering course assignment that demonstrates the full lifecycle: requirements, architecture, iterative development, and automated testing.

---

## Table of Contents

- [Features](#features)
- [Tech Stack](#tech-stack)
- [Project Structure](#project-structure)
- [Getting Started](#getting-started)
- [API Reference](#api-reference)
- [Testing](#testing)
- [Development Process](#development-process)

---

## Features

- Add tasks with a title and an optional due date
- Toggle completed / active
- Delete tasks
- Filter by **All / Active / Done**
- Data is auto-saved to `tasks.json` and survives restarts
- Single-page responsive UI — works in any modern browser, including mobile

---

## Tech Stack

| Layer | Choice | Notes |
|-------|--------|-------|
| Backend | Python 3.10+ / Flask 3 | Minimal web framework, serves REST API |
| Frontend | Vanilla HTML + JavaScript (ES6) | No build step, no framework |
| Styling | Pico.css (CDN) | Classless CSS, zero configuration |
| Storage | JSON file | No database dependency; easy to ship |
| Testing | pytest | Unit tests + Flask test-client integration tests |

**Why web instead of a desktop GUI?**
Cross-platform with no install friction (teammates on Windows/macOS/Linux all run it the same way), looks good in the demo video, and demonstrates clean front-end / back-end separation.

---

## Project Structure

```
se_project/
├── app.py                  # Flask entry point (routing layer)
├── storage.py              # TaskStore: data layer, thread-safe + atomic writes
├── templates/
│   └── index.html          # Single-page UI
├── static/
│   ├── app.js              # Frontend logic, calls REST API via fetch
│   └── style.css           # Custom styles
├── tests/
│   ├── test_storage.py     # TaskStore unit tests
│   └── test_api.py         # HTTP-layer integration tests
├── requirements.txt
├── .gitignore
└── README.md
```

**Layering**
- **Routing layer (`app.py`)** — parses HTTP, delegates to the data layer, returns JSON. No business logic.
- **Data layer (`storage.py`)** — encapsulates all JSON reads/writes. Concurrency-safe via `threading.Lock`; crash-safe via temp-file + `os.replace` atomic writes.
- **Presentation layer (`templates/` + `static/`)** — static assets. All data is loaded asynchronously through fetch.

---

## Getting Started

### Requirements
- Python 3.10 or newer
- pip

### Installation

```bash
# 1. Clone the repository
git clone <your-repo-url>
cd se_project

# 2. Create and activate a virtual environment
python -m venv .venv

# Windows (PowerShell)
.venv\Scripts\Activate.ps1
# macOS / Linux
source .venv/bin/activate

# 3. Install dependencies
pip install -r requirements.txt
```

### Run

```bash
python app.py
```

When you see `Running on http://127.0.0.1:5000`, open <http://127.0.0.1:5000> in your browser.

Press `Ctrl+C` in the terminal to stop the server.

### Reset data

```bash
# Windows
del tasks.json
# macOS / Linux
rm tasks.json
```

---

## API Reference

All endpoints exchange JSON. Base path is `/api`.

| Method | Path | Description | Request body | Response |
|--------|------|-------------|--------------|----------|
| GET | `/api/tasks` | List all tasks | — | `200` `[{...}, ...]` |
| POST | `/api/tasks` | Create a task | `{"title":"Buy groceries","due_date":"2026-05-01"}` | `201` task object |
| PATCH | `/api/tasks/<id>` | Update fields (`title` / `done` / `due_date`) | `{"done": true}` | `200` task object |
| DELETE | `/api/tasks/<id>` | Delete a task | — | `204` no content |

**Task object**
```json
{
  "id": 1,
  "title": "Buy groceries",
  "done": false,
  "due_date": "2026-05-01"
}
```

**Error codes**
- `400` — invalid input (e.g. empty title)
- `404` — task not found

**Example**
```bash
curl -X POST http://127.0.0.1:5000/api/tasks \
  -H "Content-Type: application/json" \
  -d '{"title":"Write report"}'
```

---

## Testing

The project ships with 15 test cases covering both the data layer and the HTTP layer.

```bash
pytest -v
```

Expected output:
```
tests/test_api.py ......           [ 40%]
tests/test_storage.py .........    [100%]

15 passed in 0.10s
```

**Test matrix**

| Layer | Covered behaviour |
|-------|-------------------|
| `TaskStore` | empty on init; add; reject empty title; monotonic IDs across deletes; update fields; ignore unknown fields; update/delete missing raises `KeyError`; persistence across instances |
| HTTP API | empty list; create 201; empty title 400; PATCH toggles done; DELETE 204; PATCH missing 404 |

---

## Development Process

The project follows **agile Scrum** with two sprints.

### Sprint 1 — Data Layer & Core Logic
- [x] Define the task model (`id` / `title` / `done` / `due_date`)
- [x] Implement `TaskStore`: `add` / `list` / `update` / `delete`
- [x] Atomic JSON writes + thread lock
- [x] Unit tests for `TaskStore` (9 cases)

### Sprint 2 — Web UI & REST API
- [x] Flask routes and REST endpoints
- [x] Single-page HTML + fetch-based frontend
- [x] Filtering (All / Active / Done)
- [x] Integration tests with Flask test client (6 cases)
- [x] README and demo

### Design Decisions

| Decision | Options | Chosen | Rationale |
|----------|---------|--------|-----------|
| UI form factor | Tkinter desktop vs. web | Web | Cross-platform, no install, great for demo |
| Storage | JSON vs. SQLite | JSON | Small scope, zero dependencies |
| Frontend framework | React / Vue / vanilla | Vanilla JS | Lowest learning & build cost |
| Concurrency safety | None vs. lock | `threading.Lock` + atomic write | Prevents data races under Flask threading |
# se_project

## Demo (YouTube URL)

[Click to watch the demo video]https://youtu.be/wv1QV9cteaw



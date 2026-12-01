# Knowledge Assistant Backend — Week 1 Starter

This is a minimal scaffold for the Week 1 Document Management API assignment.

## Requirements
- Python 3.10 or newer
- VS Code (optional)

## Setup

### 1. Create and activate a virtual environment
Windows PowerShell:
```powershell
python -m venv .venv
.venv\\Scripts\\Activate.ps1
```
macOS/Linux:
```bash
python -m venv .venv
source .venv/bin/activate
```

### 2. Install dependencies
```bash
pip install -e ".[dev]"
```

### 3. Run the API
```bash
uvicorn app.main:app --reload
```
Open http://127.0.0.1:8000/docs to view the interactive API docs.

### 4. Run tests
```bash
pytest
```

## Database
The default database is a local SQLite file (`knowledge_assistant.db`) created in the project directory as the application uses it. No Docker, PostgreSQL installation, or database server is needed.


## Assignment
See the Week 1 issue for the requirements, acceptance criteria, and submission expectations.

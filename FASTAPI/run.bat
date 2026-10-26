@echo off
echo Starting FastAPI with Auto-Reload...
call .\venv\Scripts\activate.bat
uvicorn app.main:app --reload

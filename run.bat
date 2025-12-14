@echo off
REM Activate virtualenv and run Flask app (Windows)
if exist venv\Scripts\activate.bat (
  call venv\Scripts\activate.bat
) else (
  echo Virtual environment not found. Create one with: python -m venv venv
)
set FLASK_APP=webcalculator.app:create_app
set FLASK_ENV=development
python -m flask run

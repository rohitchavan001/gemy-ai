@echo off
echo Starting Gemy AI Assistant...
echo.

REM Activate virtual environment
call .venv\Scripts\activate.bat

REM Set API key (embedded in code)

REM Run the app
python ui_app.py

pause

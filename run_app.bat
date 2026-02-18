@echo off
echo Starting Gemy AI Assistant...
echo.

REM Activate virtual environment
call .venv\Scripts\activate.bat

REM Set API key
set GROQ_API_KEY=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

REM Run the app
python ui_app.py

pause

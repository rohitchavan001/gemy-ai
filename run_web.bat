@echo off
echo ========================================
echo   Starting Gemy Web App
echo ========================================
echo.

REM Activate virtual environment
call .venv\Scripts\activate.bat

REM Set API key
set GROQ_API_KEY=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

echo Finding your IP address...
echo.
for /f "tokens=2 delims=:" %%a in ('ipconfig ^| findstr /c:"IPv4 Address"') do (
    set IP=%%a
    goto :found
)

:found
echo ========================================
echo   Access from your phone:
echo   http://%IP::=%:5000
echo ========================================
echo.
echo   Local access: http://localhost:5000
echo ========================================
echo.

REM Run the web app
python web_app.py

pause

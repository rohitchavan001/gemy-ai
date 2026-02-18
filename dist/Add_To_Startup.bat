@echo off
echo ========================================
echo   Add Gemy to Windows Startup
echo ========================================
echo.

set "EXE_PATH=%~dp0Gemy.exe"
set "STARTUP_FOLDER=%APPDATA%\Microsoft\Windows\Start Menu\Programs\Startup"

echo Creating shortcut in Startup folder...
echo.

powershell -Command "$WshShell = New-Object -ComObject WScript.Shell; $Shortcut = $WshShell.CreateShortcut('%STARTUP_FOLDER%\Gemy AI Assistant.lnk'); $Shortcut.TargetPath = '%EXE_PATH%'; $Shortcut.Save()"

if %ERRORLEVEL% EQU 0 (
    echo ========================================
    echo   SUCCESS!
    echo ========================================
    echo.
    echo Gemy will now start automatically
    echo when Windows starts!
    echo.
    echo Location: %STARTUP_FOLDER%
    echo.
) else (
    echo ========================================
    echo   ERROR!
    echo ========================================
    echo.
    echo Could not add to startup.
    echo Try running as Administrator.
    echo.
)

pause

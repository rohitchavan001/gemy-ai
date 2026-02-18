@echo off
echo ========================================
echo   Create Gemy Desktop Shortcut
echo ========================================
echo.

set "EXE_PATH=%~dp0Gemy.exe"
set "ICON_PATH=%~dp0gemy_icon.ico"
set "DESKTOP=%USERPROFILE%\Desktop"
set "SHORTCUT_NAME=Gemy AI Assistant"

echo Creating desktop shortcut with custom icon...
echo.

powershell -Command "$WshShell = New-Object -ComObject WScript.Shell; $Shortcut = $WshShell.CreateShortcut('%DESKTOP%\%SHORTCUT_NAME%.lnk'); $Shortcut.TargetPath = '%EXE_PATH%'; $Shortcut.IconLocation = '%ICON_PATH%'; $Shortcut.Description = 'Gemy AI Voice Assistant - Say Hey Gemy to start'; $Shortcut.WorkingDirectory = '%~dp0'; $Shortcut.Save()"

if %ERRORLEVEL% EQU 0 (
    echo ========================================
    echo   SUCCESS!
    echo ========================================
    echo.
    echo Desktop shortcut created with custom icon!
    echo.
    echo Name: %SHORTCUT_NAME%
    echo Location: %DESKTOP%
    echo Icon: Professional AI assistant icon
    echo.
    echo Double-click the shortcut to launch Gemy!
    echo.
) else (
    echo ========================================
    echo   ERROR!
    echo ========================================
    echo.
    echo Could not create shortcut.
    echo Try running as Administrator.
    echo.
)

pause

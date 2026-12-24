@echo off
chcp 65001 >nul
cd /d "%~dp0.."
uv sync
uv run python -m PyInstaller --onefile --console --name ELIZA --icon "%~dp0..\assets\icon.ico" --distpath release --workpath build --specpath build main.py
if errorlevel 1 (
    echo.
    echo Build FAILED, see error above.
    pause
    exit /b 1
)
if exist build rmdir /s /q build
echo.
echo Done: %~dp0..\release\ELIZA.exe
pause
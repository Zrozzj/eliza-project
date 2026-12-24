@echo off
chcp 65001 >nul
cd /d "%~dp0"
uv sync
uv run python -m PyInstaller --onefile --console --name ELIZA --distpath release --workpath build --specpath build main.py
if exist build rmdir /s /q build
echo.
echo Done: %~dp0release\ELIZA.exe
pause

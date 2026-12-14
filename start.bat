@echo off
cd /d "%~dp0"
start "" http://localhost:8000
where py >nul 2>nul
if errorlevel 1 (python app.py) else (py -3 app.py)
pause

@echo off
cd /d "%~dp0"
py --version || (echo Install Python from python.org first. & pause & exit /b 1)
if not exist .venv\Scripts\python.exe py -m venv .venv
if not exist .venv\Scripts\python.exe (echo Virtual environment creation failed. & pause & exit /b 1)
.venv\Scripts\python.exe -m pip install -r assettrack\requirements.txt
if errorlevel 1 (echo Dependency installation failed. & pause & exit /b 1)
start "FieldOps" /D "%~dp0" "%~dp0.venv\Scripts\python.exe" queue_server.py
start "DoctorsToday" /D "%~dp0doctorstoday" "%~dp0.venv\Scripts\python.exe" app.py
start "AssetTrack" /D "%~dp0assettrack" "%~dp0.venv\Scripts\python.exe" -m streamlit run app.py --server.address 127.0.0.1 --server.port 8501
 timeout /t 5 /nobreak >nul
start "" "http://127.0.0.1:8030/"
start "" "http://127.0.0.1:8030/operations.html"
start "" "http://127.0.0.1:8020/"
start "" "http://127.0.0.1:8501/"
start "" "%~dp0index.html"
echo Close the three server windows to stop the applications.
pause

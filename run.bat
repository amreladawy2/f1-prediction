@echo off
REM Pit Wall - one-click start on Windows. First run installs everything (a few minutes), later runs start at once.
cd /d "%~dp0"
if not exist .venv\Scripts\python.exe (
  echo Creating the Python 3.10 environment ...
  py -3.10 -m venv .venv || (echo Python 3.10 is required: install it from python.org, then run this again. & pause & exit /b 1)
  .venv\Scripts\python -m pip install --upgrade pip
  .venv\Scripts\pip install -r requirements.txt || (echo Installing the packages failed. & pause & exit /b 1)
)
if not exist config.txt (
  copy config.example.txt config.txt >nul
  echo.
  echo config.txt was created. Fill in the Neo4j connection and your API keys, save, close Notepad.
  notepad config.txt
)
echo Starting Pit Wall on http://localhost:8501 ...
.venv\Scripts\streamlit run app.py --server.port 8501
pause

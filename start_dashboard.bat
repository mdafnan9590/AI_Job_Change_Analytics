
@echo off
title AI Job Change Analytics - Startup

cd /d "%~dp0"

echo.
echo ==========================================
echo   AI JOB CHANGE PREDICTION SYSTEM
echo ==========================================
echo.

set "PYTHON=%~dp0venv\Scripts\python.exe"

if not exist "%PYTHON%" (
    echo ERROR: Virtual environment Python not found.
    echo Please check your venv folder.
    pause
    exit /b 1
)

echo [1/3] Checking FastAPI...

powershell -NoProfile -Command "try {$r=Invoke-RestMethod http://127.0.0.1:8000/health -TimeoutSec 2; if($r.model_loaded -and $r.preprocessor_loaded){exit 0}else{exit 1}} catch {exit 1}"

if errorlevel 1 (
    echo Starting FastAPI server...

    start "FastAPI Server" cmd /k ""%PYTHON%" -m uvicorn api.main:app --host 127.0.0.1 --port 8000"

    echo Waiting for FastAPI...

    set "API_READY="

    for /L %%i in (1,1,30) do (
        powershell -NoProfile -Command "try {$r=Invoke-RestMethod http://127.0.0.1:8000/health -TimeoutSec 2; if($r.model_loaded -and $r.preprocessor_loaded){exit 0}else{exit 1}} catch {exit 1}" >nul 2>&1

        if not errorlevel 1 (
            set "API_READY=YES"
            goto API_STARTED
        )

        timeout /t 1 /nobreak >nul
    )

    echo ERROR: FastAPI did not start successfully.
    pause
    exit /b 1
) else (
    echo FastAPI is already running.
)

:API_STARTED

echo.
echo [2/3] FastAPI is ready.
echo.
echo [3/3] Starting Streamlit Dashboard...
echo.

"%PYTHON%" -m streamlit run app/app.py

pause

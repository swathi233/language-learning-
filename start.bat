@echo off
REM LingoLOL Quick Start Script for Windows
REM This script sets up and runs the language learning app

setlocal enabledelayedexpansion

echo.
echo ============================================
echo   🤪 LingoLOL - Quick Start (Windows)
echo ============================================
echo.

REM Check Python
python --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Python not found! Please install Python 3.9+ from python.org
    pause
    exit /b 1
)
echo ✅ Python found

REM Create virtual environment
if not exist venv (
    echo.
    echo Creating virtual environment...
    python -m venv venv
    if errorlevel 1 (
        echo ❌ Failed to create virtual environment
        pause
        exit /b 1
    )
    echo ✅ Virtual environment created
)

REM Activate virtual environment
echo.
echo Activating virtual environment...
call venv\Scripts\activate.bat
if errorlevel 1 (
    echo ❌ Failed to activate virtual environment
    pause
    exit /b 1
)
echo ✅ Virtual environment activated

REM Install dependencies
echo.
echo Installing dependencies...
pip install --quiet -r requirements.txt
if errorlevel 1 (
    echo ❌ Failed to install dependencies
    echo Try running: pip install -r requirements.txt
    pause
    exit /b 1
)
echo ✅ Dependencies installed

REM Check .env file
if not exist .env (
    echo.
    echo ⚠️  .env file not found!
    echo Copying .env.example to .env...
    copy .env.example .env >nul
    echo.
    echo 📝 Please edit .env and add your API keys:
    echo    - Groq: https://console.groq.com
    echo    - Gemini: https://ai.google.dev
    echo.
    echo Once you've added your API key, run this script again.
    echo.
    pause
    exit /b 0
)

REM Verify setup
echo.
echo Running setup check...
python check_setup.py
if errorlevel 1 (
    echo.
    echo ❌ Setup check failed. Please fix the issues above.
    pause
    exit /b 1
)

REM Run the app
echo.
echo ============================================
echo 🚀 Starting LingoLOL...
echo.
echo 👉 Open your browser and go to:
echo    http://localhost:8000
echo.
echo Press Ctrl+C to stop the server
echo ============================================
echo.

uvicorn main:app --reload

@echo off
setlocal enabledelayedexpansion

REM Enabled Voice AI Agent - Setup Script for Windows

echo.
echo ╔════════════════════════════════════════╗
echo ║  Enabled Voice AI Agent - Setup       ║
echo ║  Windows Edition                      ║
echo ╚════════════════════════════════════════╝
echo.

REM Check Python installation
python --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Python is not installed or not in PATH
    echo    Please install Python 3.8+ from https://www.python.org/
    pause
    exit /b 1
)

echo ✅ Python found:
python --version
echo.

REM Create virtual environment
echo 📦 Creating virtual environment...
python -m venv venv
if errorlevel 1 (
    echo ❌ Failed to create virtual environment
    pause
    exit /b 1
)

REM Activate virtual environment
echo 🔄 Activating virtual environment...
call venv\Scripts\activate.bat

REM Install requirements
echo 📥 Installing dependencies...
pip install -r requirements.txt
if errorlevel 1 (
    echo ❌ Failed to install dependencies
    pause
    exit /b 1
)

echo.
echo 📝 Setting up environment configuration...

REM Create .env file if not exists
if not exist .env (
    echo Creating .env file from template...
    copy .env.example .env >nul
    echo ⚠️  Please edit .env file and add your GEMINI_API_KEY
    echo    Get your API key from: https://makersuite.google.com/app/apikey
    notepad .env
) else (
    echo ✅ .env file already exists
)

echo.
echo ╔════════════════════════════════════════╗
echo ║  Setup Complete!                      ║
echo ╚════════════════════════════════════════╝
echo.
echo 🚀 Quick Start:
echo.
echo    Text Mode:
echo    python main.py
echo.
echo    Voice Mode:
echo    python main.py --mode voice
echo.
echo    Process Audio File:
echo    python main.py --file audio.wav --output response.txt
echo.
echo 📖 For more information, see README.md
echo.
pause

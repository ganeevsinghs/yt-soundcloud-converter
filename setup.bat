@echo off
REM Auto Audio/Video Downloader Setup Script for Windows
REM This script sets up the environment and installs dependencies

echo 🎵 Setting up Auto Audio/Video Downloader...
echo ==============================================

REM Check if Python 3 is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Python 3 is not installed. Please install Python 3.9+ first.
    echo Download from: https://www.python.org/downloads/
    pause
    exit /b 1
)

REM Check Python version
for /f "tokens=2" %%i in ('python --version 2^>^&1') do set PYTHON_VERSION=%%i
echo ✅ Python %PYTHON_VERSION% detected

REM Check if ffmpeg is installed
ffmpeg -version >nul 2>&1
if errorlevel 1 (
    echo ⚠️  ffmpeg not found. Please install manually:
    echo 1. Download from: https://ffmpeg.org/download.html
    echo 2. Or use Chocolatey: choco install ffmpeg
    echo 3. Add ffmpeg to your PATH environment variable
    echo.
    echo Press any key to continue without ffmpeg (some features may not work)...
    pause >nul
) else (
    echo ✅ ffmpeg already installed
)

REM Create virtual environment
echo 🐍 Creating virtual environment...
python -m venv .venv

REM Activate virtual environment
echo 🔧 Activating virtual environment...
call .venv\Scripts\activate.bat

REM Upgrade pip
echo ⬆️  Upgrading pip...
python -m pip install --upgrade pip

REM Install dependencies
echo 📦 Installing Python dependencies...
pip install -r requirements.txt

REM Create directories
echo 📁 Creating output directories...
if not exist "AUDIOS" mkdir AUDIOS
if not exist "VIDEOS" mkdir VIDEOS

echo.
echo 🎉 Setup complete! To use the downloader:
echo.
echo 1. Activate the virtual environment:
echo    .venv\Scripts\activate.bat
echo.
echo 2. Run the downloader:
echo    python downloader.py
echo.
echo 3. Or download specific URLs:
echo    python downloader.py "https://www.youtube.com/watch?v=..."
echo.
echo 📖 See README.md for detailed usage instructions
echo.
echo Happy downloading! 🎵🎬
pause

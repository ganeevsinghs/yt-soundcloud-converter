#!/bin/bash

# Auto Audio/Video Downloader Setup Script
# This script sets up the environment and installs dependencies

echo "🎵 Setting up Auto Audio/Video Downloader..."
echo "=============================================="

# Check if Python 3 is installed
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 is not installed. Please install Python 3.9+ first."
    exit 1
fi

# Check Python version
PYTHON_VERSION=$(python3 -c 'import sys; print(".".join(map(str, sys.version_info[:2])))')
echo "✅ Python $PYTHON_VERSION detected"

# Check if ffmpeg is installed
if ! command -v ffmpeg &> /dev/null; then
    echo "⚠️  ffmpeg not found. Installing..."
    
    # Detect OS and install ffmpeg
    if [[ "$OSTYPE" == "darwin"* ]]; then
        # macOS
        if command -v brew &> /dev/null; then
            echo "📦 Installing ffmpeg via Homebrew..."
            brew install ffmpeg
        else
            echo "❌ Homebrew not found. Please install Homebrew first:"
            echo "   /bin/bash -c \"\$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)\""
            exit 1
        fi
    elif [[ "$OSTYPE" == "linux-gnu"* ]]; then
        # Linux
        if command -v apt-get &> /dev/null; then
            echo "📦 Installing ffmpeg via apt..."
            sudo apt update && sudo apt install -y ffmpeg
        elif command -v yum &> /dev/null; then
            echo "📦 Installing ffmpeg via yum..."
            sudo yum install -y ffmpeg
        else
            echo "❌ Package manager not supported. Please install ffmpeg manually."
            exit 1
        fi
    else
        echo "❌ Unsupported OS. Please install ffmpeg manually from https://ffmpeg.org/download.html"
        exit 1
    fi
else
    echo "✅ ffmpeg already installed"
fi

# Create virtual environment
echo "🐍 Creating virtual environment..."
python3 -m venv .venv

# Activate virtual environment
echo "🔧 Activating virtual environment..."
source .venv/bin/activate

# Upgrade pip
echo "⬆️  Upgrading pip..."
pip install --upgrade pip

# Install dependencies
echo "📦 Installing Python dependencies..."
pip install -r requirements.txt

# Create directories
echo "📁 Creating output directories..."
mkdir -p AUDIOS VIDEOS

echo ""
echo "🎉 Setup complete! To use the downloader:"
echo ""
echo "1. Activate the virtual environment:"
echo "   source .venv/bin/activate"
echo ""
echo "2. Run the downloader:"
echo "   python downloader.py"
echo ""
echo "3. Or download specific URLs:"
echo "   python downloader.py \"https://www.youtube.com/watch?v=...\""
echo ""
echo "📖 See README.md for detailed usage instructions"
echo ""
echo "Happy downloading! 🎵🎬"

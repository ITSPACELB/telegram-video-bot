#!/bin/bash

# Script to run Telegram Video Bot

echo "🚀 Starting Telegram Video Downloader Bot..."

# Check if virtual environment exists
if [ ! -d "venv" ]; then
    echo "📦 Creating virtual environment..."
    python3 -m venv venv
fi

# Activate virtual environment
echo "🔄 Activating virtual environment..."
source venv/bin/activate

# Install/Update requirements
echo "📥 Installing requirements..."
pip install -r requirements.txt --upgrade --quiet

# Create downloads directory if not exists
mkdir -p downloads

# Check if .env file exists
if [ ! -f ".env" ]; then
    echo "⚠️  Warning: .env file not found!"
    echo "Please create .env file with BOT_TOKEN"
    exit 1
fi

# Run the bot
echo "✅ Starting bot..."
python3 bot.py
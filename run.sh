#!/bin/bash

# Document Converter Suite - Startup Script

echo "=========================================="
echo "  Document Converter Suite"
echo "  محول الملفات الشامل"
echo "=========================================="
echo ""

# Check if virtual environment exists
if [ ! -d "venv" ]; then
    echo "Creating virtual environment..."
    python3 -m venv venv
fi

# Activate virtual environment
echo "Activating virtual environment..."
source venv/bin/activate

# Install/Update dependencies
echo "Installing dependencies..."
pip install --upgrade pip -q
pip install -r requirements.txt -q

# Check for poppler-utils (needed for PDF to image conversion)
if ! command -v pdftoppm &> /dev/null; then
    echo ""
    echo "⚠️  WARNING: poppler-utils not found!"
    echo "PDF to image conversion will not work."
    echo "Install with: sudo apt-get install poppler-utils"
    echo ""
fi

# Start the application
echo ""
echo "Starting Flask application..."
echo "=========================================="
python app.py

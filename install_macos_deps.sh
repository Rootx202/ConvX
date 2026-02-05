#!/bin/bash
# macOS Dependency Installer for File Converter
# Installs LibreOffice and other required system packages

echo "🔧 Installing macOS dependencies for File Converter..."
echo ""

# Check if Homebrew is installed
if ! command -v brew &> /dev/null; then
    echo "❌ Homebrew is not installed!"
    echo "Please install Homebrew first: https://brew.sh"
    exit 1
fi

# Install LibreOffice
echo "📝 Installing LibreOffice..."
brew install --cask libreoffice

# Install poppler for PDF processing
echo ""
echo "📄 Installing PDF utilities (poppler)..."
brew install poppler

# Verify installations
echo ""
echo "✅ Verifying installations..."

if command -v soffice &> /dev/null; then
    echo "  ✓ LibreOffice installed successfully"
else
    echo "  ✗ LibreOffice installation failed"
fi

if command -v pdftoppm &> /dev/null; then
    echo "  ✓ Poppler installed successfully"
else
    echo "  ✗ Poppler installation failed"
fi

echo ""
echo "🎉 macOS dependencies installation complete!"
echo ""
echo "Now run: pip install -r requirements.txt"

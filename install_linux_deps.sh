#!/bin/bash
# Linux Dependency Installer for File Converter
# Installs LibreOffice and other required system packages

echo "🔧 Installing Linux dependencies for File Converter..."
echo ""

# Update package list
echo "📦 Updating package list..."
sudo apt-get update

# Install LibreOffice Writer (headless - no GUI needed)
echo ""
echo "📝 Installing LibreOffice Writer..."
sudo apt-get install -y libreoffice-writer --no-install-recommends

# Install poppler-utils for PDF processing
echo ""
echo "📄 Installing PDF utilities (poppler-utils)..."
sudo apt-get install -y poppler-utils

# Verify installations
echo ""
echo "✅ Verifying installations..."

if command -v soffice &> /dev/null; then
    echo "  ✓ LibreOffice installed successfully"
else
    echo "  ✗ LibreOffice installation failed"
fi

if command -v pdftoppm &> /dev/null; then
    echo "  ✓ Poppler-utils installed successfully"
else
    echo "  ✗ Poppler-utils installation failed"
fi

echo ""
echo "🎉 Linux dependencies installation complete!"
echo ""
echo "Now run: pip install -r requirements.txt"

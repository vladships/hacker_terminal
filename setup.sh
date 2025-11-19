#!/bin/bash

# Hollywood Hacker Terminal - Setup Script
# Automated installation and setup

set -e

echo "╔═══════════════════════════════════════════════════════════════╗"
echo "║           Hollywood Hacker Terminal - Setup                  ║"
echo "╚═══════════════════════════════════════════════════════════════╝"
echo ""

# Check Python version
echo "[*] Checking Python version..."
if ! command -v python3 &> /dev/null; then
    echo "[!] Python 3 is not installed. Please install Python 3.7 or higher."
    exit 1
fi

PYTHON_VERSION=$(python3 -c 'import sys; print(".".join(map(str, sys.version_info[:2])))')
echo "[✓] Python $PYTHON_VERSION detected"

# Check pip
echo "[*] Checking pip..."
if ! command -v pip3 &> /dev/null; then
    echo "[!] pip3 is not installed. Installing..."
    python3 -m ensurepip --default-pip
fi
echo "[✓] pip is available"

# Create virtual environment (optional)
read -p "[?] Create virtual environment? (recommended) [Y/n] " -n 1 -r
echo
if [[ $REPLY =~ ^[Yy]$ ]] || [[ -z $REPLY ]]; then
    echo "[*] Creating virtual environment..."
    python3 -m venv venv
    source venv/bin/activate
    echo "[✓] Virtual environment created and activated"
fi

# Install requirements
echo "[*] Installing Python packages..."
pip3 install -r requirements.txt

if [ $? -eq 0 ]; then
    echo "[✓] All packages installed successfully"
else
    echo "[!] Some packages failed to install. Please check errors above."
    exit 1
fi

# Check for optional dependencies
echo ""
echo "[*] Checking optional dependencies..."

# Check for nmap
if command -v nmap &> /dev/null; then
    echo "[✓] nmap found - port scanning will work"
else
    echo "[!] nmap not found - install with: sudo apt-get install nmap (Linux) or brew install nmap (macOS)"
fi

# Create directories
echo ""
echo "[*] Creating directories..."
mkdir -p recordings screenshots
echo "[✓] Created recordings/ and screenshots/ directories"

# Make scripts executable
echo "[*] Making scripts executable..."
chmod +x enhanced_terminal.py hacker_terminal.py setup.sh

# Test installation
echo ""
echo "[*] Testing installation..."
python3 -c "import rich, psutil; print('[✓] Core modules imported successfully')"

echo ""
echo "╔═══════════════════════════════════════════════════════════════╗"
echo "║                    Setup Complete!                           ║"
echo "╚═══════════════════════════════════════════════════════════════╝"
echo ""
echo "Run the terminal with:"
echo "  python3 enhanced_terminal.py"
echo ""
echo "Or try the demo:"
echo "  python3 enhanced_terminal.py --demo"
echo ""
echo "For more options:"
echo "  python3 enhanced_terminal.py --help"
echo ""

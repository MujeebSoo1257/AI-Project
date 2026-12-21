#!/bin/bash
# Flask VPN System Startup Script for Linux/Mac

echo ""
echo "============================================================"
echo "         FLASK VPN SYSTEM - STARTUP SCRIPT"
echo "============================================================"
echo ""

# Check if Python virtual environment exists
if [ ! -d ".venv" ]; then
    echo "Creating Python virtual environment..."
    python3 -m venv .venv
    echo "Virtual environment created!"
fi

# Activate virtual environment
echo "Activating virtual environment..."
source .venv/bin/activate

# Install requirements
echo "Installing dependencies..."
pip install -r requirements.txt -q

# Start the VPN server
echo ""
echo "============================================================"
echo "Starting Flask VPN Server..."
echo "============================================================"
echo ""

python "vpn system.py"

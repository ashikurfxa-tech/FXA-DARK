#!/data/data/com.termux/files/usr/bin/bash
# ╔══════════════════════════════════════╗
# ║  FXA-DARK — Installer                ║
# ╚══════════════════════════════════════╝

clear
echo ""
echo "  ╔══════════════════════════════════════╗"
echo "  ║   🦅  FXA-DARK  v1.0 — INSTALLER     ║"
echo "  ╚══════════════════════════════════════╝"
echo ""

# Storage
echo "  [1/5] Setting up storage..."
termux-setup-storage
sleep 1

# System packages
echo "  [2/5] Installing system packages..."
pkg update -y && pkg upgrade -y
pkg install python git nmap aircrack-ng whois dnsutils termux-api -y

# Python packages
echo "  [3/5] Installing Python packages..."
pip install fastapi uvicorn httpx requests pyngrok pillow --break-system-packages

# Create directories
echo "  [4/5] Creating directories..."
mkdir -p /sdcard/FXA-DARK/captures
mkdir -p /sdcard/FXA-DARK/logs

# Clone repo
echo "  [5/5] Cloning FXA-DARK..."
if [ -d "FXA-DARK" ]; then
  echo "  Folder exists. Pulling updates..."
  cd FXA-DARK && git pull origin main
else
  git clone https://github.com/ashikurfxa-tech/FXA-DARK.git
  cd FXA-DARK
fi

echo ""
echo "  ╔══════════════════════════════════════╗"
echo "  ║   ✅  Installation Complete!          ║"
echo "  ║   Run: bash run.sh                   ║"
echo "  ╚══════════════════════════════════════╝"
echo ""

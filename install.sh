#!/data/data/com.termux/files/usr/bin/bash
clear
echo ""
echo "  ╔══════════════════════════════════════╗"
echo "  ║   FXA-DARK v2.0 — INSTALLER          ║"
echo "  ╚══════════════════════════════════════╝"
echo ""
echo "  [1/4] Storage permission নিচ্ছে..."
termux-setup-storage
sleep 2
echo "  [2/4] Packages update হচ্ছে..."
pkg update -y && pkg upgrade -y
pkg install python git curl wget termux-api libjpeg-turbo libpng -y
echo "  [3/4] Python libraries install হচ্ছে..."
pip install flask requests pyngrok pillow --break-system-packages
echo "  [4/4] Folders তৈরি হচ্ছে..."
mkdir -p /sdcard/FXA-DARK/captures
mkdir -p /sdcard/FXA-DARK/logs
echo ""
echo "  ╔══════════════════════════════════════╗"
echo "  ║   ✅  Installation Complete!          ║"
echo "  ║   Run: python main.py                ║"
echo "  ╚══════════════════════════════════════╝"
echo ""

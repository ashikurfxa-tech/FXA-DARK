#!/data/data/com.termux/files/usr/bin/bash
# ╔══════════════════════════════════════╗
# ║  FXA-DARK — Updater                  ║
# ╚══════════════════════════════════════╝
echo ""
echo "  [*] Updating FXA-DARK..."
cd ~/FXA-DARK
git pull origin main
pip install -r requirements.txt --break-system-packages -q
echo "  [✓] Update complete."
echo ""

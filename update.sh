#!/data/data/com.termux/files/usr/bin/bash
echo ""
echo "  [*] FXA-DARK update হচ্ছে..."
cd ~/FXA-DARK
git pull origin main
pip install -r requirements.txt --break-system-packages -q
echo "  [✓] Update সম্পন্ন।"
echo ""

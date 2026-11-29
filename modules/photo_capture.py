# ╔══════════════════════════════════════╗
# ║  Tool 12 — Photo Capture             ║
# ╚══════════════════════════════════════╝

import os
import subprocess
import time

GREEN  = "\033[92m"
CYAN   = "\033[96m"
RED    = "\033[91m"
YELLOW = "\033[93m"
BOLD   = "\033[1m"
RESET  = "\033[0m"

SAVE_DIR = "/sdcard/FXA-DARK/captures"
os.makedirs(SAVE_DIR, exist_ok=True)

def capture_photo():
    print(CYAN + BOLD + """
╔══════════════════════════════════════╗
║      Photo Capture                   ║
╚══════════════════════════════════════╝
""" + RESET)

    print(YELLOW + "  Camera options:\n" + RESET)
    print(GREEN + "  [1] Front Camera" + RESET)
    print(GREEN + "  [2] Back Camera\n" + RESET)

    cam = input(CYAN + "  Select → " + RESET).strip()
    cam_id = "front" if cam == "1" else "back"

    timestamp = time.strftime("%Y%m%d_%H%M%S")
    filename  = f"{SAVE_DIR}/photo_{cam_id}_{timestamp}.jpg"

    print(YELLOW + f"\n  [*] Capturing from {cam_id} camera...\n" + RESET)

    result = subprocess.run(
        ["termux-camera-photo", "-c", cam_id, filename],
        capture_output=True, text=True, timeout=15
    )

    if os.path.exists(filename):
        size = os.path.getsize(filename)
        print(GREEN + f"  [✓] Photo saved!" + RESET)
        print(CYAN  + f"  Path : {filename}" + RESET)
        print(CYAN  + f"  Size : {size} bytes\n" + RESET)
    else:
        print(RED + "  [!] Capture failed." + RESET)
        print(CYAN + "  Make sure termux-api is installed:" + RESET)
        print(CYAN + "  pkg install termux-api" + RESET)
        print(CYAN + "  Also install Termux:API app from F-Droid\n" + RESET)

    input(GREEN + "  Press Enter to return..." + RESET)

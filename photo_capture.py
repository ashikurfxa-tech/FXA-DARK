import os
import subprocess
import time

G  = "\033[92m"
C  = "\033[96m"
R  = "\033[91m"
Y  = "\033[93m"
B  = "\033[1m"
RS = "\033[0m"

SAVE_DIR = "/sdcard/FXA-DARK/captures"
os.makedirs(SAVE_DIR, exist_ok=True)

def capture_photo():
    print(C + B + """
╔══════════════════════════════════════╗
║      Photo Capture                   ║
╚══════════════════════════════════════╝
""" + RS)

    print(G + "  [1] Front Camera" + RS)
    print(G + "  [2] Back Camera\n" + RS)

    cam    = input(C + "  Select → " + RS).strip()
    cam_id = "front" if cam == "1" else "back"

    timestamp = time.strftime("%Y%m%d_%H%M%S")
    filename  = SAVE_DIR + "/photo_" + cam_id + "_" + timestamp + ".jpg"

    print(Y + "\n  [*] " + cam_id + " camera দিয়ে ছবি তোলা হচ্ছে...\n" + RS)

    result = subprocess.run(
        ["termux-camera-photo", "-c", cam_id, filename],
        capture_output=True, text=True, timeout=15
    )

    if os.path.exists(filename):
        size = os.path.getsize(filename)
        print(G + "  [✓] ছবি save হয়েছে!" + RS)
        print(C + "  Path : " + filename + RS)
        print(C + "  Size : " + str(size) + " bytes\n" + RS)
    else:
        print(R + "  [!] ছবি তোলা ব্যর্থ।" + RS)
        print(C + "  Fix: pkg install termux-api" + RS)
        print(C + "  F-Droid থেকে Termux:API app install করুন।\n" + RS)

    input(G + "  Enter চাপুন..." + RS)

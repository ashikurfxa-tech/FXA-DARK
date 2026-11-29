#!/usr/bin/env python3
# ╔══════════════════════════════════════════════════════╗
# ║          FXA-DARK  v1.0  — Main Entry                ║
# ║          Author : ASHIKUR FXA                        ║
# ║          Platform: Termux Android                    ║
# ╚══════════════════════════════════════════════════════╝

import os
import sys
import time

from config import PROJECT_NAME, VERSION, AUTHOR, GITHUB
from modules.wifi_password   import find_wifi_password
from modules.wifi_jammer     import jam_wifi
from modules.email_info      import email_info
from modules.account_finder  import account_finder
from modules.phishing        import start_phishing
from modules.message_bomb    import message_bomb
from modules.photo_capture   import capture_photo

# ── ANSI Colors ──────────────────────────────────────────
BLACK   = "\033[40m"
GREEN   = "\033[92m"
CYAN    = "\033[96m"
YELLOW  = "\033[93m"
RED     = "\033[91m"
WHITE   = "\033[97m"
BOLD    = "\033[1m"
RESET   = "\033[0m"
BLINK   = "\033[5m"

# ── Banner ───────────────────────────────────────────────
def banner():
    os.system("clear")
    print(GREEN + BOLD + """
╔══════════════════════════════════════════════════════════╗
║                                                          ║
║    ███████╗██╗  ██╗ █████╗       ██████╗  █████╗ ██████╗║
║    ██╔════╝╚██╗██╔╝██╔══██╗      ██╔══██╗██╔══██╗██╔══██╗║
║    █████╗   ╚███╔╝ ███████║ ████╗██║  ██║███████║██████╔╝║
║    ██╔══╝   ██╔██╗ ██╔══██║ ╚═══╝██║  ██║██╔══██║██╔══██╗║
║    ██║     ██╔╝ ██╗██║  ██║      ██████╔╝██║  ██║██║  ██║║
║    ╚═╝     ╚═╝  ╚═╝╚═╝  ╚═╝      ╚═════╝ ╚═╝  ╚═╝╚═╝  ╚═╝║
║                                                          ║
╠══════════════════════════════════════════════════════════╣
║""" + RESET + CYAN + BOLD + """  TOOLKIT FOR TERMUX ANDROID """ + RESET + GREEN + BOLD + """                            ║
║""" + RESET + YELLOW + """  Version : v1.0  │  Author : ASHIKUR FXA            """ + GREEN + BOLD + """║
║""" + RESET + CYAN + """  GitHub  : github.com/ashikurfxa-tech/FXA-DARK    """ + GREEN + BOLD + """    ║
╚══════════════════════════════════════════════════════════╝
""" + RESET)

# ── Main Menu ─────────────────────────────────────────────
def menu():
    print(GREEN + BOLD + """
╔══════════════════════════════════════════════════════════╗
║                     [ MAIN MENU ]                        ║
╠═══════════════════════════╦══════════════════════════════╣
║  [01] WiFi Password       ║  [07] Instagram Phishing     ║
║  [02] WiFi Jammer         ║  [08] TikTok Phishing        ║
║  [03] Email Info          ║  [09] WhatsApp Phishing      ║
║  [04] Account Finder      ║  [10] Telegram Phishing      ║
║  [05] Facebook Phishing   ║  [11] IMO Phishing           ║
║  [06] Message Bombing     ║  [12] Photo Capture          ║
╠═══════════════════════════╩══════════════════════════════╣
║           [13] INSTALL / UPDATE TOOL                     ║
║           [14] PROJECT INFORMATION                       ║
║           [00] EXIT                                      ║
╚══════════════════════════════════════════════════════════╝
""" + RESET)

# ── Info Page ─────────────────────────────────────────────
def project_info():
    os.system("clear")
    print(CYAN + BOLD + f"""
╔══════════════════════════════════════════════════════════╗
║               PROJECT INFORMATION                        ║
╠══════════════════════════════════════════════════════════╣
║  Name     : FXA-DARK                                     ║
║  Version  : v1.0                                         ║
║  Author   : ASHIKUR FXA                                  ║
║  Language : Python 3                                     ║
║  Platform : Termux Android                               ║
║  Backend  : FastAPI                                      ║
║  Frontend : HTML / CSS / JavaScript                      ║
║  GitHub   : github.com/ashikurfxa-tech/FXA-DARK          ║
╚══════════════════════════════════════════════════════════╝
""" + RESET)
    input(GREEN + "  Press Enter to return..." + RESET)

# ── Update Tool ───────────────────────────────────────────
def install_update():
    os.system("clear")
    print(YELLOW + BOLD + "\n  [*] Pulling latest from GitHub...\n" + RESET)
    ret = os.system(f"git pull origin main")
    if ret == 0:
        print(GREEN + "\n  [✓] Update successful!\n" + RESET)
    else:
        print(RED + "\n  [✗] Update failed. Check internet/git.\n" + RESET)
    os.system("pip install -r requirements.txt -q")
    print(GREEN + "  [✓] Dependencies refreshed.\n" + RESET)
    input(GREEN + "  Press Enter to return..." + RESET)

# ── Router ────────────────────────────────────────────────
def route(choice):
    actions = {
        "01": find_wifi_password,
        "02": jam_wifi,
        "03": email_info,
        "04": account_finder,
        "05": lambda: start_phishing("facebook"),
        "06": message_bomb,
        "07": lambda: start_phishing("instagram"),
        "08": lambda: start_phishing("tiktok"),
        "09": lambda: start_phishing("whatsapp"),
        "10": lambda: start_phishing("telegram"),
        "11": lambda: start_phishing("imo"),
        "12": capture_photo,
        "13": install_update,
        "14": project_info,
    }
    fn = actions.get(choice)
    if fn:
        os.system("clear")
        fn()
    else:
        print(RED + "\n  [!] Invalid option. Try again.\n" + RESET)
        time.sleep(1)

# ── Main Loop ─────────────────────────────────────────────
def main():
    while True:
        banner()
        menu()
        try:
            choice = input(GREEN + BOLD +
                "  Select Option → " + RESET).strip()
        except KeyboardInterrupt:
            print(GREEN + "\n\n  [*] FXA-DARK closed. Goodbye.\n" + RESET)
            sys.exit(0)
        if choice == "00":
            print(GREEN + "\n  [*] FXA-DARK closed. Goodbye.\n" + RESET)
            sys.exit(0)
        route(choice)

if __name__ == "__main__":
    main()

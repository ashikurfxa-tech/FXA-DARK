#!/usr/bin/env python3
# =====================================================
#   FXA-DARK v2.0 — Main Entry
#   Author  : ASHIKUR FXA
#   Platform: Termux Android
#   GitHub  : github.com/ashikurfxa-tech/FXA-DARK
# =====================================================

import os
import sys
import time

from config import PROJECT_NAME, VERSION, AUTHOR, GITHUB

from modules.wifi_password  import find_wifi_password
from modules.wifi_jammer    import jam_wifi
from modules.email_info     import email_info
from modules.account_finder import account_finder
from modules.phishing       import start_phishing
from modules.message_bomb   import message_bomb
from modules.photo_capture  import capture_photo

# Colors
G  = "\033[92m"
C  = "\033[96m"
Y  = "\033[93m"
R  = "\033[91m"
W  = "\033[97m"
B  = "\033[1m"
RS = "\033[0m"

def banner():
    os.system("clear")
    print(G + B + """
╔══════════════════════════════════════════════════════════╗
║  ███████╗██╗  ██╗ █████╗      ██████╗  █████╗ ██████╗  ║
║  ██╔════╝╚██╗██╔╝██╔══██╗     ██╔══██╗██╔══██╗██╔══██╗ ║
║  █████╗   ╚███╔╝ ███████║████╗██║  ██║███████║██████╔╝ ║
║  ██╔══╝   ██╔██╗ ██╔══██║╚═══╝██║  ██║██╔══██║██╔══██╗ ║
║  ██║     ██╔╝██╗ ██║  ██║     ██████╔╝██║  ██║██║  ██║ ║
║  ╚═╝     ╚═╝ ╚═╝ ╚═╝  ╚═╝     ╚═════╝ ╚═╝  ╚═╝╚═╝  ╚═╝ ║
╠══════════════════════════════════════════════════════════╣
║""" + RS + C + B + "  Advanced Termux Toolkit v" + VERSION + "                       " + G + B + """║
║""" + RS + Y + "  Author : " + AUTHOR + "                              " + G + B + """║
║""" + RS + C + "  GitHub : github.com/ashikurfxa-tech/FXA-DARK          " + G + B + """║
╚══════════════════════════════════════════════════════════╝
""" + RS)

def menu():
    print(G + B + """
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
║           [13] UPDATE TOOL                               ║
║           [14] PROJECT INFO                              ║
║           [00] EXIT                                      ║
╚══════════════════════════════════════════════════════════╝
""" + RS)

def project_info():
    os.system("clear")
    print(C + B + """
╔══════════════════════════════════════════════════════╗
║            PROJECT INFORMATION                       ║
╠══════════════════════════════════════════════════════╣
║  Name     : FXA-DARK                                 ║
║  Version  : v2.0                                     ║
║  Author   : ASHIKUR FXA                              ║
║  Language : Python 3                                 ║
║  Platform : Termux Android                           ║
║  Backend  : Flask                                    ║
║  GitHub   : github.com/ashikurfxa-tech/FXA-DARK      ║
╚══════════════════════════════════════════════════════╝
""" + RS)
    input(G + "  Enter চাপুন..." + RS)

def update_tool():
    os.system("clear")
    print(Y + B + "\n  [*] GitHub থেকে update নামছে...\n" + RS)
    ret = os.system("git pull origin main")
    if ret == 0:
        print(G + "\n  [✓] Update সফল!\n" + RS)
    else:
        print(R + "\n  [✗] Update ব্যর্থ। Internet চেক করুন।\n" + RS)
    os.system("pip install -r requirements.txt --break-system-packages -q")
    print(G + "  [✓] Packages refresh হয়েছে।\n" + RS)
    input(G + "  Enter চাপুন..." + RS)

def route(choice):
    os.system("clear")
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
        "13": update_tool,
        "14": project_info,
    }
    fn = actions.get(choice)
    if fn:
        fn()
    else:
        print(R + "\n  [!] ভুল নম্বর। আবার চেষ্টা করুন।\n" + RS)
        time.sleep(1)

def main():
    while True:
        banner()
        menu()
        try:
            choice = input(G + B + "  Select Option → " + RS).strip()
        except KeyboardInterrupt:
            print(G + "\n\n  [*] FXA-DARK বন্ধ হয়েছে।\n" + RS)
            sys.exit(0)
        if choice == "00":
            print(G + "\n  [*] FXA-DARK বন্ধ হয়েছে।\n" + RS)
            sys.exit(0)
        route(choice)

if __name__ == "__main__":
    main()

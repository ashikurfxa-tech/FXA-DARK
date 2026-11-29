# ╔══════════════════════════════════════╗
# ║  Tool 01 — WiFi Password Finder      ║
# ╚══════════════════════════════════════╝

import os
import subprocess

GREEN  = "\033[92m"
CYAN   = "\033[96m"
RED    = "\033[91m"
YELLOW = "\033[93m"
BOLD   = "\033[1m"
RESET  = "\033[0m"

def find_wifi_password():
    print(CYAN + BOLD + """
╔══════════════════════════════════════╗
║      WiFi Password Finder            ║
╚══════════════════════════════════════╝
""" + RESET)

    # Termux needs root or wpa_supplicant access
    wpa_path = "/data/misc/wifi/wpa_supplicant.conf"
    alt_path = "/sdcard/wpa_supplicant.conf"

    found = False

    # Try root read
    result = subprocess.run(
        ["su", "-c", f"cat {wpa_path}"],
        capture_output=True, text=True
    )

    if result.returncode == 0 and result.stdout:
        content = result.stdout
        found   = True
    else:
        # Try termux-wifi-scaninfo fallback
        result2 = subprocess.run(
            ["termux-wifi-connectioninfo"],
            capture_output=True, text=True
        )
        content = result2.stdout
        found   = bool(content.strip())

    if found and content:
        networks = []
        current  = {}
        for line in content.splitlines():
            line = line.strip()
            if line == "network={":
                current = {}
            elif line == "}":
                if current:
                    networks.append(current)
            elif "=" in line:
                k, _, v = line.partition("=")
                current[k.strip()] = v.strip().strip('"')

        if networks:
            print(GREEN + f"  Found {len(networks)} network(s):\n" + RESET)
            for i, net in enumerate(networks, 1):
                ssid = net.get("ssid", "Unknown")
                psk  = net.get("psk", "No password / Open")
                print(YELLOW + f"  [{i}] SSID     : {ssid}" + RESET)
                print(GREEN  + f"      Password : {psk}\n" + RESET)
        else:
            print(CYAN + content + RESET)
    else:
        print(RED + """
  [!] Root access required for full WiFi password dump.
  [*] Showing current connection info instead:
""" + RESET)
        os.system("termux-wifi-connectioninfo 2>/dev/null || ip addr show wlan0")

    input(GREEN + "\n  Press Enter to return..." + RESET)

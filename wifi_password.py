import os
import subprocess

G  = "\033[92m"
C  = "\033[96m"
R  = "\033[91m"
Y  = "\033[93m"
B  = "\033[1m"
RS = "\033[0m"

def find_wifi_password():
    print(C + B + """
╔══════════════════════════════════════╗
║      WiFi Password Finder            ║
╚══════════════════════════════════════╝
""" + RS)

    result = subprocess.run(
        ["su", "-c", "cat /data/misc/wifi/wpa_supplicant.conf"],
        capture_output=True, text=True
    )

    if result.returncode == 0 and result.stdout:
        content  = result.stdout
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
            print(G + "  Found " + str(len(networks)) + " network(s):\n" + RS)
            for i, net in enumerate(networks, 1):
                ssid = net.get("ssid", "Unknown")
                psk  = net.get("psk", "No password / Open")
                print(Y + "  [" + str(i) + "] SSID     : " + ssid + RS)
                print(G + "      Password : " + psk + "\n" + RS)
        else:
            print(C + content + RS)
    else:
        print(Y + "  [*] Root ছাড়া current connection দেখাচ্ছে:\n" + RS)
        os.system("termux-wifi-connectioninfo 2>/dev/null || ip addr show wlan0")

    input(G + "\n  Enter চাপুন..." + RS)

# ╔══════════════════════════════════════╗
# ║  Tool 03 — Email Information Gather  ║
# ╚══════════════════════════════════════╝

import requests
import json

GREEN  = "\033[92m"
CYAN   = "\033[96m"
RED    = "\033[91m"
YELLOW = "\033[93m"
BOLD   = "\033[1m"
RESET  = "\033[0m"

def email_info():
    print(CYAN + BOLD + """
╔══════════════════════════════════════╗
║      Email Information Gatherer      ║
╚══════════════════════════════════════╝
""" + RESET)

    email = input(CYAN + "  Enter email address → " + RESET).strip()

    if "@" not in email or "." not in email:
        print(RED + "  [!] Invalid email format." + RESET)
        input(GREEN + "\n  Press Enter to return..." + RESET)
        return

    domain = email.split("@")[1]
    print(YELLOW + f"\n  [*] Gathering info for: {email}\n" + RESET)

    # MX record check
    try:
        import subprocess
        mx = subprocess.run(
            ["nslookup", "-type=MX", domain],
            capture_output=True, text=True, timeout=8
        )
        print(GREEN + "  [MX Records]" + RESET)
        for line in mx.stdout.splitlines():
            if "mail" in line.lower() or "MX" in line:
                print(CYAN + f"  {line.strip()}" + RESET)
    except Exception:
        print(RED + "  [!] MX lookup failed." + RESET)

    # WHOIS domain info
    try:
        whois = subprocess.run(
            ["whois", domain],
            capture_output=True, text=True, timeout=10
        )
        print(GREEN + "\n  [WHOIS Info]" + RESET)
        keywords = ["Registrar","Creation","Expiry","Name Server","Country","Email"]
        for line in whois.stdout.splitlines():
            for kw in keywords:
                if kw.lower() in line.lower():
                    print(CYAN + f"  {line.strip()}" + RESET)
                    break
    except Exception:
        print(RED + "  [!] WHOIS lookup failed." + RESET)

    # Gravatar check
    import hashlib
    email_hash = hashlib.md5(email.lower().encode()).hexdigest()
    gravatar   = f"https://www.gravatar.com/avatar/{email_hash}?d=404"
    try:
        r = requests.get(gravatar, timeout=5)
        if r.status_code == 200:
            print(GREEN + f"\n  [✓] Gravatar found: {gravatar}" + RESET)
        else:
            print(YELLOW + "\n  [~] No Gravatar profile." + RESET)
    except Exception:
        pass

    print(GREEN + "\n  [✓] Email info gathering complete.\n" + RESET)
    input(GREEN + "  Press Enter to return..." + RESET)

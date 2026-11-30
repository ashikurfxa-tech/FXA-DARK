import subprocess
import hashlib
import requests

G  = "\033[92m"
C  = "\033[96m"
R  = "\033[91m"
Y  = "\033[93m"
B  = "\033[1m"
RS = "\033[0m"

def email_info():
    print(C + B + """
╔══════════════════════════════════════╗
║      Email Information Gatherer      ║
╚══════════════════════════════════════╝
""" + RS)

    email = input(C + "  Email address দিন → " + RS).strip()

    if "@" not in email or "." not in email:
        print(R + "  [!] ভুল email format।" + RS)
        input(G + "\n  Enter চাপুন..." + RS)
        return

    domain = email.split("@")[1]
    print(Y + "\n  [*] " + email + " সম্পর্কে তথ্য নামছে...\n" + RS)

    # MX Records
    try:
        mx = subprocess.run(
            ["nslookup", "-type=MX", domain],
            capture_output=True, text=True, timeout=8
        )
        print(G + "  [MX Records]" + RS)
        for line in mx.stdout.splitlines():
            if "mail" in line.lower() or "MX" in line:
                print(C + "  " + line.strip() + RS)
    except Exception:
        print(R + "  [!] MX lookup ব্যর্থ।" + RS)

    # WHOIS
    try:
        whois = subprocess.run(
            ["whois", domain],
            capture_output=True, text=True, timeout=10
        )
        print(G + "\n  [WHOIS Info]" + RS)
        keywords = ["registrar","creation","expiry","name server","country","email"]
        for line in whois.stdout.splitlines():
            if any(k in line.lower() for k in keywords):
                print(C + "  " + line.strip() + RS)
    except Exception:
        print(R + "  [!] WHOIS lookup ব্যর্থ।" + RS)

    # Gravatar
    email_hash = hashlib.md5(email.lower().encode()).hexdigest()
    try:
        r = requests.get(
            "https://www.gravatar.com/avatar/" + email_hash + "?d=404",
            timeout=5
        )
        if r.status_code == 200:
            print(G + "\n  [✓] Gravatar পাওয়া গেছে।" + RS)
        else:
            print(Y + "\n  [~] Gravatar নেই।" + RS)
    except Exception:
        pass

    print(G + "\n  [✓] Email info সম্পন্ন।\n" + RS)
    input(G + "  Enter চাপুন..." + RS)

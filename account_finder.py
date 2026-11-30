import hashlib
import requests

G  = "\033[92m"
C  = "\033[96m"
R  = "\033[91m"
Y  = "\033[93m"
B  = "\033[1m"
RS = "\033[0m"

def account_finder():
    print(C + B + """
╔══════════════════════════════════════╗
║      Account Finder by Email         ║
╚══════════════════════════════════════╝
""" + RS)

    email = input(C + "  Email address দিন → " + RS).strip()

    if "@" not in email:
        print(R + "  [!] ভুল email।" + RS)
        input(G + "\n  Enter চাপুন..." + RS)
        return

    email_hash = hashlib.md5(email.lower().encode()).hexdigest()
    username   = email.split("@")[0]
    headers    = {"User-Agent": "Mozilla/5.0"}
    found      = []

    print(Y + "\n  [*] " + email + " খোঁজা হচ্ছে...\n" + RS)

    # Gravatar
    try:
        r = requests.get(
            "https://www.gravatar.com/avatar/" + email_hash + "?d=404",
            timeout=5
        )
        if r.status_code == 200:
            found.append("Gravatar")
            print(G + "  [✓] Gravatar      — FOUND" + RS)
        else:
            print(R + "  [✗] Gravatar      — Not found" + RS)
    except Exception:
        print(Y + "  [~] Gravatar      — Timeout" + RS)

    # GitHub
    try:
        r = requests.get(
            "https://api.github.com/search/users?q=" + email + "+in:email",
            headers=headers, timeout=5
        )
        if r.json().get("total_count", 0) > 0:
            found.append("GitHub")
            print(G + "  [✓] GitHub        — FOUND" + RS)
        else:
            print(R + "  [✗] GitHub        — Not found" + RS)
    except Exception:
        print(Y + "  [~] GitHub        — Timeout" + RS)

    # Social platforms
    platforms = {
        "Instagram" : "https://www.instagram.com/" + username + "/",
        "TikTok"    : "https://www.tiktok.com/@" + username,
        "Reddit"    : "https://www.reddit.com/user/" + username,
        "Pinterest" : "https://www.pinterest.com/" + username + "/",
        "Twitter"   : "https://twitter.com/" + username,
        "Tumblr"    : "https://" + username + ".tumblr.com/",
    }

    print(Y + "\n  [*] Social platforms চেক হচ্ছে...\n" + RS)
    for name, url in platforms.items():
        try:
            r = requests.get(url, headers=headers, timeout=6, allow_redirects=True)
            if r.status_code == 200 and "not found" not in r.text.lower()[:300]:
                found.append(name)
                print(G + "  [✓] " + name.ljust(14) + " — FOUND  → " + url + RS)
            else:
                print(R + "  [✗] " + name.ljust(14) + " — Not found" + RS)
        except Exception:
            print(Y + "  [~] " + name.ljust(14) + " — Timeout" + RS)

    print(G + "\n  [✓] সম্পন্ন। " + str(len(found)) + "টি platform এ পাওয়া গেছে।\n" + RS)
    input(G + "  Enter চাপুন..." + RS)

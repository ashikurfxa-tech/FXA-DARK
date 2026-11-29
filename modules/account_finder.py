# ╔══════════════════════════════════════╗
# ║  Tool 04 — Account Finder by Email   ║
# ╚══════════════════════════════════════╝

import requests

GREEN  = "\033[92m"
CYAN   = "\033[96m"
RED    = "\033[91m"
YELLOW = "\033[93m"
BOLD   = "\033[1m"
RESET  = "\033[0m"

PLATFORMS = {
    "Gravatar"  : "https://www.gravatar.com/avatar/{}?d=404",
    "GitHub"    : "https://api.github.com/search/users?q={}+in:email",
    "WordPress" : "https://en.gravatar.com/{}.json",
}

def account_finder():
    print(CYAN + BOLD + """
╔══════════════════════════════════════╗
║      Account Finder by Email         ║
╚══════════════════════════════════════╝
""" + RESET)

    email = input(CYAN + "  Enter email address → " + RESET).strip()

    if "@" not in email:
        print(RED + "  [!] Invalid email." + RESET)
        input(GREEN + "\n  Press Enter to return..." + RESET)
        return

    import hashlib
    email_hash = hashlib.md5(email.lower().encode()).hexdigest()
    username   = email.split("@")[0]

    print(YELLOW + f"\n  [*] Searching accounts for: {email}\n" + RESET)
    found = []

    headers = {"User-Agent": "Mozilla/5.0"}

    # Gravatar
    try:
        r = requests.get(
            f"https://www.gravatar.com/avatar/{email_hash}?d=404",
            timeout=5
        )
        if r.status_code == 200:
            found.append("Gravatar")
            print(GREEN + "  [✓] Gravatar      — FOUND" + RESET)
        else:
            print(RED   + "  [✗] Gravatar      — Not found" + RESET)
    except Exception:
        print(RED + "  [!] Gravatar check failed." + RESET)

    # GitHub
    try:
        r = requests.get(
            f"https://api.github.com/search/users?q={email}+in:email",
            headers=headers, timeout=5
        )
        data = r.json()
        if data.get("total_count", 0) > 0:
            found.append("GitHub")
            print(GREEN + "  [✓] GitHub        — FOUND" + RESET)
        else:
            print(RED   + "  [✗] GitHub        — Not found" + RESET)
    except Exception:
        print(RED + "  [!] GitHub check failed." + RESET)

    # Platforms via username
    social = {
        "Twitter/X"  : f"https://twitter.com/{username}",
        "Instagram"  : f"https://www.instagram.com/{username}/",
        "TikTok"     : f"https://www.tiktok.com/@{username}",
        "Reddit"     : f"https://www.reddit.com/user/{username}",
        "Pinterest"  : f"https://www.pinterest.com/{username}/",
        "Tumblr"     : f"https://{username}.tumblr.com/",
    }

    print(YELLOW + "\n  [*] Checking social platforms by username...\n" + RESET)
    for platform, url in social.items():
        try:
            r = requests.get(url, headers=headers, timeout=6, allow_redirects=True)
            if r.status_code == 200 and "not found" not in r.text.lower()[:500]:
                found.append(platform)
                print(GREEN + f"  [✓] {platform:<14} — FOUND  → {url}" + RESET)
            else:
                print(RED   + f"  [✗] {platform:<14} — Not found" + RESET)
        except Exception:
            print(YELLOW + f"  [~] {platform:<14} — Timeout" + RESET)

    print(GREEN + f"\n  [✓] Done. Found on {len(found)} platform(s).\n" + RESET)
    input(GREEN + "  Press Enter to return..." + RESET)

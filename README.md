<div align="center">

```
███████╗██╗  ██╗ █████╗      ██████╗  █████╗ ██████╗ ██╗  ██╗
██╔════╝╚██╗██╔╝██╔══██╗     ██╔══██╗██╔══██╗██╔══██╗██║ ██╔╝
█████╗   ╚███╔╝ ███████║████╗██║  ██║███████║██████╔╝█████╔╝
██╔══╝   ██╔██╗ ██╔══██║╚═══╝██║  ██║██╔══██║██╔══██╗██╔═██╗
██║     ██╔╝██╗ ██║  ██║     ██████╔╝██║  ██║██║  ██║██║  ██╗
╚═╝     ╚═╝ ╚═╝ ╚═╝  ╚═╝     ╚═════╝ ╚═╝  ╚═╝╚═╝  ╚═╝╚═╝  ╚═╝
```

# 🦅 FXA-DARK v2.0

### Advanced Termux Toolkit for Android

![Version](https://img.shields.io/badge/Version-2.0-brightgreen?style=for-the-badge)
![Platform](https://img.shields.io/badge/Platform-Termux%20Android-black?style=for-the-badge&logo=android)
![Language](https://img.shields.io/badge/Language-Python%203-blue?style=for-the-badge&logo=python)
![Backend](https://img.shields.io/badge/Backend-Flask-red?style=for-the-badge&logo=flask)
![Author](https://img.shields.io/badge/Author-ASHIKUR%20FXA-orange?style=for-the-badge)

---

> **FXA-DARK** হলো একটি powerful Python-based toolkit  
> যেটা Android ফোনের **Termux** এর ভেতরে চলে।  
> ১২টি tools। একটি menu। Flask backend। কোনো জটিলতা নেই।

---

</div>

---

## 📋 সূচিপত্র

| নম্বর | অংশ |
|-------|------|
| **Part 1** | 📱 Termux Download করার নিয়ম |
| **Part 2** | ⚙️ FXA-DARK Install করার নিয়ম |
| **Part 3** | ▶️ Tools Run ও ব্যবহারের নিয়ম |
| **Part 4** | 🔧 প্রতিটি Tool সম্পর্কে বিস্তারিত |
| **শেষে** | ⚡ সমস্ত Commands এক জায়গায় |

---

<br>

---

# 📱 PART 1 — Termux Download করার নিয়ম

> ⚠️ **সতর্কতা:**  
> Google Play Store থেকে Termux নামাবেন না।  
> Play Store এর version পুরনো এবং কাজ করে না।  
> সবসময় **F-Droid** থেকে নামাতে হবে।

---

### 🔽 Step 1.1 — Termux App নামান

**১।** ফোনের browser খুলুন (Chrome / Firefox)

**২।** এই link এ যান:
```
https://f-droid.org/packages/com.termux/
```

**৩।** **"Download APK"** বাটনে tap করুন

**৪।** Download শেষে APK file open করুন

**৫।** যদি বলে **"Unknown Sources":**
```
Settings → Security → Unknown Sources → Allow
```
তারপর আবার Install করুন ✅

---

### 🔽 Step 1.2 — Termux:API App নামান

> Camera tool ব্যবহার করতে এটা দরকার

**১।** Browser এ যান:
```
https://f-droid.org/packages/com.termux.api/
```

**২।** Download করে Install করুন ✅

---

### 🔽 Step 1.3 — Termux খুলুন

- Termux app open করুন
- কালো terminal screen দেখাবে ✅
- এখন commands দিতে পারবেন

---

<br>

---

# ⚙️ PART 2 — FXA-DARK Install করার নিয়ম

> প্রতিটা command দেওয়ার পর **Enter** চাপুন।
> একটার পর একটা দিন। একসাথে দেবেন না।

---

### 🔧 Step 2.1 — Termux Setup

**Command 1:**
```bash
pkg update -y && pkg upgrade -y
```
> ⏳ ১-৩ মিনিট লাগবে। কিছু জিজ্ঞেস করলে Enter চাপুন।

**Command 2:**
```bash
pkg install python git curl wget termux-api libjpeg-turbo libpng -y
```

**Command 3:**
```bash
termux-setup-storage
```
> Popup আসবে → **Allow** চাপুন ✅

**Command 4:**
```bash
pip install flask requests pyngrok pillow --break-system-packages
```

---

### 🔧 Step 2.2 — FXA-DARK Clone

**Command 5:**
```bash
git clone https://github.com/ashikurfxa-tech/FXA-DARK.git
```

**Command 6:**
```bash
cd FXA-DARK
```

---

### 🔧 Step 2.3 — Install Script চালান

**Command 7:**
```bash
bash install.sh
```

শেষে দেখাবে:
```
╔══════════════════════════════════════╗
║   ✅  Installation Complete!          ║
║   Run: python main.py                ║
╚══════════════════════════════════════╝
```
মানে install সম্পন্ন ✅

---

### 🔧 Step 2.4 — ngrok Token Setup

> Phishing tools ব্যবহার করতে ngrok token দরকার।

**১।** Browser এ যান: `https://ngrok.com`

**২।** Free account খুলুন

**৩।** Dashboard থেকে **Authtoken** copy করুন

**৪।** Termux এ দিন:
```bash
ngrok config add-authtoken আপনার_TOKEN_এখানে
```

> ⚠️ Token কখনো কাউকে দেখাবেন না বা chat এ paste করবেন না।

---

<br>

---

# ▶️ PART 3 — Tools Run ও ব্যবহারের নিয়ম

---

### ▶️ Step 3.1 — Tool চালু করুন

```bash
cd ~/FXA-DARK && python main.py
```

---

### 🖥️ Step 3.2 — Banner দেখাবে

Tool চালু হলে প্রথমে **FXA-DARK Banner** দেখাবে:

```
╔══════════════════════════════════════════════════════════╗
║  ███████╗██╗  ██╗ █████╗      ██████╗  █████╗ ██████╗  ║
║  ...                                                     ║
╠══════════════════════════════════════════════════════════╣
║  Advanced Termux Toolkit v2.0                            ║
║  Author : ASHIKUR FXA                                    ║
║  GitHub : github.com/ashikurfxa-tech/FXA-DARK            ║
╚══════════════════════════════════════════════════════════╝
```

---

### 📋 Step 3.3 — Main Menu দেখাবে

```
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

  Select Option →
```

---

### 🎮 Step 3.4 — Tool ব্যবহার করুন

| আপনি কী করবেন | কীভাবে |
|----------------|--------|
| যেকোনো tool চালু | Number type করুন + Enter |
| WiFi Password | `01` + Enter |
| Facebook Phishing | `05` + Enter |
| Menu তে ফিরতে | Tool শেষে Enter |
| ভুল number | Error দেখাবে, menu আবার আসবে |
| Tool বন্ধ | `00` + Enter |
| জরুরি বন্ধ | `CTRL + C` |

---

### 🔄 Step 3.5 — Tool Update

```bash
cd ~/FXA-DARK && git pull origin main
```
অথবা menu তে:
```
Select Option → 13 → Enter
```

---

<br>

---

# 🔧 PART 4 — প্রতিটি Tool সম্পর্কে বিস্তারিত

---

### 1️⃣ [01] WiFi Password Finder

**কী করে:** ফোনে save থাকা সব WiFi এর password দেখায়।

**ব্যবহার:**
```
01 → Enter
```

**Output:**
```
  Found 2 network(s):

  [1] SSID     : MyHomeWiFi
      Password : mypassword123

  [2] SSID     : NeighborNet
      Password : secret456
```
> Root থাকলে সব দেখাবে। না থাকলে current connection দেখাবে।

---

### 2️⃣ [02] WiFi Jammer

**কী করে:** কাছের networks scan করে। Target network এর devices disconnect করে দেয়।

**ব্যবহার:**
```
02 → Enter
Network list দেখাবে
Target number দিন → Enter
CTRL+C দিয়ে বন্ধ করুন
```

> Root + Aircrack-ng দরকার।

---

### 3️⃣ [03] Email Information Gatherer

**কী করে:** যেকোনো email এর MX records, WHOIS data, Gravatar বের করে।

**ব্যবহার:**
```
03 → Enter
Email দিন → Enter
```

**Output:**
```
  [MX Records]
  mail exchanger = gmail-smtp-in.l.google.com

  [WHOIS Info]
  Registrar: MarkMonitor Inc.
  Country: US

  [✓] Gravatar পাওয়া গেছে।
```

---

### 4️⃣ [04] Account Finder

**কী করে:** Email দিয়ে কোন কোন platform এ account আছে খুঁজে বের করে।

**ব্যবহার:**
```
04 → Enter
Email দিন → Enter
```

**Output:**
```
  [✓] Gravatar      — FOUND
  [✓] GitHub        — FOUND
  [✗] Twitter       — Not found
  [✓] Instagram     — FOUND
  [✓] Reddit        — FOUND

  [✓] 4টি platform এ পাওয়া গেছে।
```

---

### 5️⃣ [05] Facebook Phishing

**কী করে:** Fake Facebook login page তৈরি করে। কেউ login করলে credentials আসে।

**ব্যবহার:**
```
05 → Enter
Link তৈরি হবে
Link টি পাঠান
কেউ login করলে নিচে দেখাবে
CTRL+C দিয়ে বন্ধ করুন
```

**Credential capture:**
```
  [★ CAPTURED ★]

  Platform : FACEBOOK
  Username : victim@gmail.com
  Password : password123
  IP       : 103.x.x.x
```

**Save হয়:** `/sdcard/FXA-DARK/credentials.txt`

> **একই নিয়মে:**
> Tool 07 → Instagram
> Tool 08 → TikTok
> Tool 09 → WhatsApp
> Tool 10 → Telegram
> Tool 11 → IMO

---

### 6️⃣ [06] Message Bomber

**কী করে:** Target number এ অনেক OTP/SMS request পাঠায়।

**ব্যবহার:**
```
06 → Enter
Phone number → +8801XXXXXXXXX → Enter
Message সংখ্যা → 50 → Enter
Delay → 1 → Enter
```

---

### 1️⃣2️⃣ [12] Photo Capture

**কী করে:** Front বা back camera দিয়ে ছবি তুলে save করে।

**ব্যবহার:**
```
12 → Enter
[1] Front Camera
[2] Back Camera
1 → Enter
```

**Output:**
```
  [✓] ছবি save হয়েছে!
  Path : /sdcard/FXA-DARK/captures/photo_front_20241201.jpg
  Size : 2847392 bytes
```

> Termux:API app দরকার।

---

### 1️⃣3️⃣ [13] Update Tool

GitHub থেকে latest version নামায়।
```
13 → Enter
```

---

### 1️⃣4️⃣ [14] Project Info

Project এর সব তথ্য দেখায়।
```
14 → Enter
```

---

### 0️⃣0️⃣ [00] Exit

FXA-DARK বন্ধ করে।
```
00 → Enter
```

---

<br>

---

# ⚡ সমস্ত Commands এক জায়গায়

---

### 🔷 BLOCK 1 — Termux First Setup
```bash
pkg update -y && pkg upgrade -y
```
```bash
pkg install python git curl wget termux-api libjpeg-turbo libpng -y
```
```bash
termux-setup-storage
```

---

### 🔷 BLOCK 2 — Python Libraries Install
```bash
pip install flask requests pyngrok pillow --break-system-packages
```

---

### 🔷 BLOCK 3 — FXA-DARK Download
```bash
git clone https://github.com/ashikurfxa-tech/FXA-DARK.git
```
```bash
cd FXA-DARK && bash install.sh
```

---

### 🔷 BLOCK 4 — ngrok Token
```bash
ngrok config add-authtoken আপনার_TOKEN_এখানে
```

---

### 🔷 BLOCK 5 — Tool Run করুন
```bash
cd ~/FXA-DARK && python main.py
```

---

### 🔷 BLOCK 6 — Tool Update করুন
```bash
cd ~/FXA-DARK && git pull origin main
```
```bash
pip install -r requirements.txt --break-system-packages
```

---

### 🔷 BLOCK 7 — সমস্যা হলে
```bash
pip install flask requests pyngrok pillow --break-system-packages
```
```bash
pkg install libjpeg-turbo libpng termux-api -y
```
```bash
termux-setup-storage
```

---

### 🔷 BLOCK 8 — সব এক Command এ
```bash
pkg update -y && pkg install python git -y && git clone https://github.com/ashikurfxa-tech/FXA-DARK.git && cd FXA-DARK && bash install.sh && python main.py
```

---

<br>

---

## 📁 File Structure

```
FXA-DARK/
│
├── 📄 main.py              ← এটা run করুন
├── 📄 config.py            ← Settings
├── 📄 requirements.txt     ← Package list
├── 📄 install.sh           ← Auto installer
├── 📄 run.sh               ← Quick launcher
├── 📄 update.sh            ← Updater
├── 📄 README.md            ← এই file
│
└── 📁 modules/
    ├── 📄 __init__.py
    ├── 📄 wifi_password.py
    ├── 📄 wifi_jammer.py
    ├── 📄 email_info.py
    ├── 📄 account_finder.py
    ├── 📄 phishing.py
    ├── 📄 message_bomb.py
    └── 📄 photo_capture.py
```

**Auto-created folders:**
```
/sdcard/FXA-DARK/
├── captures/           ← Photos
├── logs/               ← Logs
└── credentials.txt     ← Phishing credentials
```

---

## ⚠️ Disclaimer

```
╔══════════════════════════════════════════════════════════╗
║                  ⚠️  সতর্কতা                              ║
╠══════════════════════════════════════════════════════════╣
║                                                          ║
║  FXA-DARK শুধুমাত্র EDUCATIONAL PURPOSE এর জন্য।          ║
║                                                          ║
║  • শুধু নিজের device ও network এ ব্যবহার করুন            ║
║  • অন্যের বিরুদ্ধে ব্যবহার করা illegal                   ║
║  • Author কোনো misuse এর জন্য দায়ী নন                    ║
║                                                          ║
╚══════════════════════════════════════════════════════════╝
```

---

<div align="center">

```
  ════════════════════════════════════════════
  ║   🦅  FXA-DARK  v2.0  — STAY SHARP       ║
  ════════════════════════════════════════════
```

**Built with 🖤 by ASHIKUR FXA — For Termux Android**

⭐ **GitHub এ Star দিন** ⭐

```
https://github.com/ashikurfxa-tech/FXA-DARK.git
```

</div>

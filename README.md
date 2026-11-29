<div align="center">

```
███████╗██╗  ██╗ █████╗       ██████╗  █████╗ ██████╗ ██╗  ██╗
██╔════╝╚██╗██╔╝██╔══██╗      ██╔══██╗██╔══██╗██╔══██╗██║ ██╔╝
█████╗   ╚███╔╝ ███████║ ████╗██║  ██║███████║██████╔╝█████╔╝
██╔══╝   ██╔██╗ ██╔══██║ ╚═══╝██║  ██║██╔══██║██╔══██╗██╔═██╗
██║     ██╔╝ ██╗██║  ██║      ██████╔╝██║  ██║██║  ██║██║  ██╗
╚═╝     ╚═╝  ╚═╝╚═╝  ╚═╝      ╚═════╝ ╚═╝  ╚═╝╚═╝  ╚═╝╚═╝  ╚═╝
```

# 🦅 FXA-DARK v1.0

### Advanced Termux Toolkit for Android

![Version](https://img.shields.io/badge/Version-1.0-brightgreen?style=for-the-badge)
![Platform](https://img.shields.io/badge/Platform-Termux%20Android-black?style=for-the-badge&logo=android)
![Language](https://img.shields.io/badge/Language-Python%203-blue?style=for-the-badge&logo=python)
![Author](https://img.shields.io/badge/Author-ASHIKUR%20FXA-orange?style=for-the-badge)

---

> **FXA-DARK** হলো একটি powerful Python-based hacking toolkit  
> যেটা Android ফোনের **Termux** এর ভেতরে চলে।  
> ১২টি tools। একটি menu। কোনো জটিলতা নেই।

---

</div>

---

## 📋 সূচিপত্র / Table of Contents

| নম্বর | অংশ |
|-------|------|
| **Part 1** | Termux Download করার নিয়ম |
| **Part 2** | FXA-DARK Install করার নিয়ম |
| **Part 3** | Tools Run ও ব্যবহারের নিয়ম |
| **Part 4** | প্রতিটি Tool সম্পর্কে বিস্তারিত |
| **শেষে** | সমস্ত Commands এক জায়গায় |

---

<br>

---

# 🟢 PART 1 — Termux Download করার নিয়ম

> ⚠️ **সতর্কতা:** Google Play Store থেকে Termux নামাবেন না।  
> Play Store এর version পুরনো এবং কাজ করে না।  
> সবসময় **F-Droid** থেকে নামাতে হবে।

---

## 📥 Step 1.1 — F-Droid থেকে Termux নামান

**১।** আপনার ফোনের browser খুলুন (Chrome / Firefox যেকোনো)

**২।** এই link এ যান:
```
https://f-droid.org/packages/com.termux/
```

**৩।** **"Download APK"** বাটনে tap করুন

**৪।** Download শেষ হলে APK file open করুন

**৫।** যদি বলে **"Unknown Sources"** — তাহলে:
```
Settings → Security → Unknown Sources → Allow করুন
```
তারপর আবার Install করুন

**৬।** Install শেষ। ✅

---

## 📥 Step 1.2 — Termux:API নামান (Camera tool এর জন্য দরকার)

**১।** Browser এ এই link এ যান:
```
https://f-droid.org/packages/com.termux.api/
```

**২।** **"Download APK"** tap করুন

**৩।** Install করুন ✅

---

## 📥 Step 1.3 — Termux খুলুন

- Termux app open করুন
- একটি **কালো terminal screen** দেখাবে
- এটাই সঠিক ✅
- এখন আপনি commands দিতে পারবেন

---

<br>

---

# 🔵 PART 2 — FXA-DARK Install করার নিয়ম

> এই Part এ আপনি step by step জানবেন  
> কীভাবে Termux এ FXA-DARK install করতে হয়।

---

## ⚙️ Step 2.1 — Termux প্রথমবার Setup করুন

Termux খুলুন। নিচের commands গুলো **একটার পর একটা** type করুন।  
প্রতিটির পর **Enter** চাপুন।

**Command 1 — Termux update করুন:**
```bash
pkg update -y && pkg upgrade -y
```
> ⏳ এটা ১-৩ মিনিট সময় নেবে। কিছু জিজ্ঞেস করলে **Enter** চাপুন।

**Command 2 — দরকারি tools install করুন:**
```bash
pkg install python git curl wget -y
```

**Command 3 — Storage permission নিন:**
```bash
termux-setup-storage
```
> একটা popup আসবে। **Allow** চাপুন।

**Command 4 — Termux API install করুন:**
```bash
pkg install termux-api -y
```

**Command 5 — Python ঠিকমতো আছে কিনা দেখুন:**
```bash
python --version
```
> দেখাবে: `Python 3.x.x` — মানে ঠিক আছে ✅

---

## 📦 Step 2.2 — FXA-DARK Clone করুন

**Command 6 — GitHub থেকে Project নামান:**
```bash
git clone https://github.com/ashikurfxa-tech/FXA-DARK.git
```

**Command 7 — Project folder এ ঢুকুন:**
```bash
cd FXA-DARK
```

---

## 🔧 Step 2.3 — Auto Installer চালান

**Command 8 — Installer run করুন:**
```bash
bash install.sh
```

Installer নিজে নিজে করবে:
- ✅ Storage setup
- ✅ সব packages install
- ✅ Python libraries install
- ✅ দরকারি folders তৈরি
- ✅ Configuration setup

Installation শেষে দেখাবে:
```
╔══════════════════════════════════════╗
║   ✅  Installation Complete!          ║
║   Run: bash run.sh                   ║
╚══════════════════════════════════════╝
```

মানে সব শেষ। FXA-DARK install হয়ে গেছে। ✅

---

<br>

---

# 🟡 PART 3 — Tools Run ও ব্যবহারের নিয়ম

---

## ▶️ Step 3.1 — FXA-DARK চালু করুন

**Command 9 — Tool run করুন:**
```bash
bash run.sh
```

অথবা সরাসরি:
```bash
cd ~/FXA-DARK && python main.py
```

---

## 🖥️ Step 3.2 — Banner দেখাবে

Tool চালু হলে প্রথমে **FXA-DARK Banner** দেখাবে:

```
╔══════════════════════════════════════════════════════════╗
║                                                          ║
║   ███████╗██╗  ██╗ █████╗      ██████╗  █████╗ ██████╗  ║
║   ...                                                    ║
╠══════════════════════════════════════════════════════════╣
║   TOOLKIT FOR TERMUX ANDROID                             ║
║   Version : v1.0  │  Author : ASHIKUR FXA                ║
╚══════════════════════════════════════════════════════════╝
```

---

## 📋 Step 3.3 — Main Menu দেখাবে

Banner এর নিচে **Main Menu** আসবে:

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
║           [13] INSTALL / UPDATE TOOL                     ║
║           [14] PROJECT INFORMATION                       ║
║           [00] EXIT                                      ║
╚══════════════════════════════════════════════════════════╝

  Select Option →
```

---

## 🎮 Step 3.4 — Tool ব্যবহার করুন

| আপনি কী করবেন | কীভাবে |
|----------------|--------|
| যেকোনো tool চালু করতে | Number type করুন + Enter |
| যেমন WiFi Password | `01` type করুন + Enter |
| যেমন Facebook Phishing | `05` type করুন + Enter |
| Main menu তে ফিরে আসতে | Tool শেষে Enter চাপুন |
| ভুল number দিলে | Error দেখাবে, menu আবার আসবে |
| Tool বন্ধ করতে | `00` type করুন + Enter |
| জরুরি বন্ধ করতে | `CTRL + C` চাপুন |

---

## 🔄 Step 3.5 — Tool Update করুন

```bash
cd ~/FXA-DARK
bash update.sh
```

অথবা Menu তে গিয়ে:
```
Select Option → 13
Enter
```

---

<br>

---

# 🔴 PART 4 — প্রতিটি Tool সম্পর্কে বিস্তারিত

---

### 1️⃣ [01] WiFi Password Finder
**কী করে:** আপনার ফোনে save থাকা সব WiFi এর password দেখায়।

**ব্যবহার:**
```
Select Option → 01 → Enter
```

**Output দেখাবে:**
```
  Found 3 network(s):

  [1] SSID     : MyHomeWiFi
      Password : mypassword123

  [2] SSID     : NeighborNet
      Password : secret456
```

**দরকার:** Root access থাকলে ভালো। ছাড়াও current connection info দেখাবে।

---

### 2️⃣ [02] WiFi Jammer
**কী করে:** কাছের WiFi network গুলো scan করে। Target করা network এ connected devices কে disconnect করে দেয়।

**ব্যবহার:**
```
Select Option → 02 → Enter
Network list দেখাবে
Target এর number দিন → Enter
CTRL+C চাপলে জামিং বন্ধ হবে
```

**দরকার:** Root + Aircrack-ng + Monitor mode support।

---

### 3️⃣ [03] Email Information Gatherer
**কী করে:** যেকোনো email address এর বিস্তারিত তথ্য বের করে — MX records, WHOIS data, Gravatar profile।

**ব্যবহার:**
```
Select Option → 03 → Enter
Email দিন → target@gmail.com → Enter
```

**Output:**
```
  [MX Records]
  mail exchanger = gmail-smtp-in.l.google.com

  [WHOIS Info]
  Registrar: MarkMonitor Inc.
  Country: US

  [✓] Gravatar found
```

---

### 4️⃣ [04] Account Finder by Email
**কী করে:** Email দিয়ে কোন কোন platform এ account আছে সেটা খুঁজে বের করে।

**ব্যবহার:**
```
Select Option → 04 → Enter
Email দিন → Enter
```

**Output:**
```
  [✓] Gravatar      — FOUND
  [✓] GitHub        — FOUND
  [✗] Twitter/X     — Not found
  [✓] Instagram     — FOUND
  [✓] Reddit        — FOUND

  [✓] Done. Found on 4 platform(s).
```

---

### 5️⃣ [05] Facebook Phishing Page
**কী করে:** হুবহু Facebook এর মতো দেখতে একটি fake login page তৈরি করে। ngrok দিয়ে public link বানায়। কেউ login করলে তার username ও password আপনার কাছে আসে।

**ব্যবহার:**
```
Select Option → 05 → Enter
Link তৈরি হবে
Link টি victim কে পাঠান
সে login করলে credentials দেখাবে
CTRL+C চাপলে বন্ধ হবে
```

**Output যখন কেউ login করবে:**
```
  [★ CREDENTIALS CAPTURED ★]

  Platform : FACEBOOK
  Username : victim@gmail.com
  Password : theirpassword123
  IP       : 103.x.x.x
```

**Credentials save হয়:** `/sdcard/FXA-DARK/credentials.txt`

> **একই নিয়মে কাজ করে:** Tool 07 (Instagram), 08 (TikTok),  
> 09 (WhatsApp), 10 (Telegram), 11 (IMO)

---

### 6️⃣ [06] Message Bomber
**কী করে:** Target phone number এ অনেকগুলো OTP/SMS request পাঠায়।

**ব্যবহার:**
```
Select Option → 06 → Enter
Phone number দিন → +8801XXXXXXXXX → Enter
Message সংখ্যা দিন → 50 → Enter
Delay দিন → 1 → Enter
```

**Output:**
```
  [*] Bombing +8801XXXXXXXXX with 50 messages...
  [✓] Sent 47/100
```

---

### 7️⃣ [07] Instagram Phishing
একই নিয়ম — Tool 05 এর মতো। Instagram এর fake page তৈরি করে।

---

### 8️⃣ [08] TikTok Phishing
একই নিয়ম — Tool 05 এর মতো। TikTok এর fake page তৈরি করে।

---

### 9️⃣ [09] WhatsApp Phishing
একই নিয়ম — Tool 05 এর মতো। WhatsApp Web এর fake page তৈরি করে।

---

### 🔟 [10] Telegram Phishing
একই নিয়ম — Tool 05 এর মতো। Telegram Web এর fake page তৈরি করে।

---

### 1️⃣1️⃣ [11] IMO Phishing
একই নিয়ম — Tool 05 এর মতো। IMO এর fake page তৈরি করে।

---

### 1️⃣2️⃣ [12] Photo Capture
**কী করে:** ফোনের front বা back camera দিয়ে ছবি তুলে save করে।

**ব্যবহার:**
```
Select Option → 12 → Enter

  [1] Front Camera
  [2] Back Camera

Select → 1 → Enter
```

**Output:**
```
  [✓] Photo saved!
  Path : /sdcard/FXA-DARK/captures/photo_front_20241201_143022.jpg
  Size : 2847392 bytes
```

**দরকার:** Termux:API app installed + `pkg install termux-api`

---

### 1️⃣3️⃣ [13] Install / Update Tool
**কী করে:** GitHub থেকে latest version নামায় এবং সব packages update করে।

---

### 1️⃣4️⃣ [14] Project Information
**কী করে:** Project এর সব তথ্য দেখায় — version, author, language, github।

---

### 0️⃣0️⃣ [00] Exit
**কী করে:** FXA-DARK বন্ধ করে terminal এ ফিরে যায়।

---

<br>

---

# ⚡ সমস্ত Commands এক জায়গায়

> নিচের সব commands copy করুন এবং Termux এ একটার পর একটা run করুন।  
> এই commands দিয়ে আপনি Termux setup থেকে শুরু করে Tool চালানো পর্যন্ত সব করতে পারবেন।

---

## 🔷 BLOCK 1 — Termux First Time Setup

```bash
pkg update -y && pkg upgrade -y
pkg install python git curl wget -y
termux-setup-storage
pkg install termux-api -y
python --version
```

---

## 🔷 BLOCK 2 — FXA-DARK Install

```bash
git clone https://github.com/ashikurfxa-tech/FXA-DARK.git
cd FXA-DARK
bash install.sh
```

---

## 🔷 BLOCK 3 — FXA-DARK Run করুন

```bash
cd ~/FXA-DARK
bash run.sh
```

---

## 🔷 BLOCK 4 — Phishing এর জন্য ngrok Token Setup

```bash
# ngrok.com এ free account খুলুন
# Dashboard থেকে Authtoken copy করুন
# নিচের command এ YOUR_TOKEN এর জায়গায় paste করুন
ngrok config add-authtoken YOUR_TOKEN_HERE
```

---

## 🔷 BLOCK 5 — Tool Update করুন

```bash
cd ~/FXA-DARK
bash update.sh
```

---

## 🔷 BLOCK 6 — সমস্যা হলে এই commands দিন

```bash
# Pillow install problem হলে
pkg install libjpeg-turbo libpng -y
pip install pillow --break-system-packages

# সব packages আবার install করুন
pip install fastapi uvicorn requests pyngrok pillow --break-system-packages

# Storage problem হলে
termux-setup-storage

# Permission problem হলে
chmod +x install.sh run.sh update.sh
```

---

## 🔷 BLOCK 7 — সব এক Command এ (Full Install + Run)

```bash
pkg update -y && pkg install python git -y && git clone https://github.com/ashikurfxa-tech/FXA-DARK.git && cd FXA-DARK && bash install.sh && bash run.sh
```

---

<br>

---

## ⚠️ Disclaimer

```
╔══════════════════════════════════════════════════════════╗
║                  ⚠️  সতর্কতা / DISCLAIMER                ║
╠══════════════════════════════════════════════════════════╣
║                                                          ║
║  FXA-DARK শুধুমাত্র EDUCATIONAL PURPOSE এর জন্য।          ║
║                                                          ║
║  • শুধু নিজের device ও network এ ব্যবহার করুন            ║
║  • অন্যের বিরুদ্ধে ব্যবহার করা illegal                   ║
║  • Author কোনো misuse এর জন্য দায়ী নন                    ║
║  • আপনার দেশের আইন জানুন ও মানুন                         ║
║                                                          ║
╚══════════════════════════════════════════════════════════╝
```

---

<div align="center">

```
  ════════════════════════════════════════════
  ║   🦅  FXA-DARK  v1.0  — STAY SHARP       ║
  ════════════════════════════════════════════
```

**Built with 🖤 by ASHIKUR FXA — For Termux Android**

⭐ **GitHub এ Star দিন যদি কাজে লেগে থাকে** ⭐

```
https://github.com/ashikurfxa-tech/FXA-DARK.git
```

</div>

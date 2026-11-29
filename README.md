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

![Version](https://img.shields.io/badge/Version-1.0-brightgreen?style=for-the-badge&logo=github)
![Platform](https://img.shields.io/badge/Platform-Termux%20Android-black?style=for-the-badge&logo=android)
![Language](https://img.shields.io/badge/Language-Python%203-blue?style=for-the-badge&logo=python)
![Backend](https://img.shields.io/badge/Backend-FastAPI-teal?style=for-the-badge&logo=fastapi)
![License](https://img.shields.io/badge/License-MIT-red?style=for-the-badge)
![Author](https://img.shields.io/badge/Author-ASHIKUR%20FXA-orange?style=for-the-badge)

---

> **FXA-DARK** is a powerful, hacker-style terminal toolkit  
> built entirely in Python for Termux Android.  
> 12 tools. One menu. Zero complexity.

---

</div>

## 📋 Table of Contents

| # | Section |
|---|---------|
| 1 | [What is FXA-DARK](#-what-is-fxa-dark) |
| 2 | [Tool List](#-tool-list) |
| 3 | [Requirements](#-requirements) |
| 4 | [Install Termux on Android](#-step-1--install-termux-on-android) |
| 5 | [First Time Setup in Termux](#-step-2--first-time-termux-setup) |
| 6 | [Install FXA-DARK](#-step-3--install-fxa-dark) |
| 7 | [Run the Tool](#-step-4--run-fxa-dark) |
| 8 | [Main Menu Guide](#-main-menu-guide) |
| 9 | [How Each Tool Works](#-how-each-tool-works) |
| 10 | [Update the Tool](#-update-fxa-dark) |
| 11 | [File Structure](#-file-structure) |
| 12 | [Troubleshooting](#-troubleshooting) |
| 13 | [Important Notes](#-important-notes) |
| 14 | [Author](#-author) |

---

## 🦅 What is FXA-DARK?

**FXA-DARK** is a fully Python-based hacking toolkit that runs inside **Termux** on Android phones.

It comes with **12 built-in tools** including:

- 📶 WiFi Password Finder & Jammer
- 📧 Email Information Gatherer
- 🔍 Social Account Finder
- 🎣 Phishing Pages for 6 platforms
- 💣 Message Bomber
- 📸 Silent Photo Capture

All tools launch from a **single beautiful terminal menu**.  
No complicated setup. Just install and run.

---

## 🛠 Tool List

```
╔══════════════════════════════════════════════════════════╗
║                     [ TOOLS LIST ]                       ║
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
```

---

## 📦 Requirements

| Requirement | Detail |
|-------------|--------|
| Android Version | 7.0 or higher |
| Termux App | Latest version from F-Droid |
| Termux:API App | From F-Droid (for camera tool) |
| Internet | Required for ngrok tunnel & phishing |
| Root | Optional (needed for WiFi Jammer) |
| Python | 3.x (installed via Termux) |
| Storage | Minimum 200MB free |

---

## 📱 STEP 1 — Install Termux on Android

> ⚠️ **IMPORTANT:** Do NOT install Termux from Google Play Store.  
> The Play Store version is outdated and broken.  
> Always install from **F-Droid**.

### How to Install Termux from F-Droid:

**Step 1.1** — Open your phone browser

**Step 1.2** — Go to this link:
```
https://f-droid.org/packages/com.termux/
```

**Step 1.3** — Tap **Download APK**

**Step 1.4** — Open the downloaded APK file  
If it says "Install from unknown sources":
- Go to **Settings → Security → Unknown Sources → Allow**

**Step 1.5** — Tap **Install**

**Step 1.6** — Also install **Termux:API** from F-Droid:
```
https://f-droid.org/packages/com.termux.api/
```

**Step 1.7** — Open **Termux** app  
You will see a black terminal screen. That is correct. ✅

---

## ⚙️ STEP 2 — First Time Termux Setup

After opening Termux for the first time, type these commands one by one.  
Press **Enter** after each command.

### 2.1 — Update Termux packages:
```bash
pkg update -y && pkg upgrade -y
```
> This will take 1-3 minutes. Press **Enter** if it asks anything.

### 2.2 — Install required system tools:
```bash
pkg install python git curl wget -y
```

### 2.3 — Allow Termux to access phone storage:
```bash
termux-setup-storage
```
> A popup will appear. Tap **Allow**.

### 2.4 — Install Termux:API tools:
```bash
pkg install termux-api -y
```

### 2.5 — Verify Python is installed:
```bash
python --version
```
> You should see something like: `Python 3.11.x` ✅

---

## 🚀 STEP 3 — Install FXA-DARK

You have **two ways** to install FXA-DARK:

---

### ✅ Method A — Automatic Install (Recommended)

Just run this single command in Termux:

```bash
git clone https://github.com/ashikurfxa-tech/FXA-DARK.git && cd FXA-DARK && bash install.sh
```

The installer will automatically:
- ✅ Set up storage access
- ✅ Update all packages
- ✅ Install Python libraries
- ✅ Create required folders
- ✅ Set up configuration

---

### ✅ Method B — Manual Step by Step Install

**Step 3.1** — Clone the project from GitHub:
```bash
git clone https://github.com/ashikurfxa-tech/FXA-DARK.git
```

**Step 3.2** — Enter the project folder:
```bash
cd FXA-DARK
```

**Step 3.3** — Run the installer:
```bash
bash install.sh
```

**Step 3.4** — Wait for installation to complete.  
You will see this message when done:
```
╔══════════════════════════════════════╗
║   ✅  Installation Complete!          ║
║   Run: bash run.sh                   ║
╚══════════════════════════════════════╝
```

---

## ▶️ STEP 4 — Run FXA-DARK

### Method A — Using run script:
```bash
bash run.sh
```

### Method B — Direct Python:
```bash
cd ~/FXA-DARK
python main.py
```

### Method C — From anywhere (shortcut):
```bash
cd ~/FXA-DARK && python main.py
```

---

## 🖥️ What Happens After Running

When you run the tool, you will first see the **FXA-DARK Banner**:

```
╔══════════════════════════════════════════════════════════╗
║                                                          ║
║    ███████╗██╗  ██╗ █████╗       ██████╗  █████╗ ██████╗║
║    ...                                                   ║
║                                                          ║
╠══════════════════════════════════════════════════════════╣
║  TOOLKIT FOR TERMUX ANDROID                              ║
║  Version : v1.0  │  Author : ASHIKUR FXA                 ║
║  GitHub  : github.com/ashikurfxa-tech/FXA-DARK           ║
╚══════════════════════════════════════════════════════════╝
```

Then the **Main Menu** appears below the banner:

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

Type the number and press **Enter** to launch any tool.

---

## 📖 Main Menu Guide

| Input | Action |
|-------|--------|
| `01` | Launch WiFi Password Finder |
| `02` | Launch WiFi Jammer |
| `03` | Launch Email Info Gatherer |
| `04` | Launch Account Finder |
| `05` | Launch Facebook Phishing Page |
| `06` | Launch Message Bomber |
| `07` | Launch Instagram Phishing Page |
| `08` | Launch TikTok Phishing Page |
| `09` | Launch WhatsApp Phishing Page |
| `10` | Launch Telegram Phishing Page |
| `11` | Launch IMO Phishing Page |
| `12` | Launch Photo Capture |
| `13` | Update Tool from GitHub |
| `14` | View Project Information |
| `00` | Exit FXA-DARK |

> **Wrong input?** An error message will appear and the menu will reload automatically.

---

## 🔧 How Each Tool Works

---

### 🔐 [01] WiFi Password Finder

**What it does:**  
Reads saved WiFi passwords from your Android device.

**How to use:**
```
Select Option → 01
Press Enter
```

**What you will see:**
```
╔══════════════════════════════════════╗
║      WiFi Password Finder            ║
╚══════════════════════════════════════╝

  Found 3 network(s):

  [1] SSID     : MyHomeWiFi
      Password : mypassword123

  [2] SSID     : NeighborNet
      Password : secret456
```

**Requirements:**
- Root access for full dump
- Without root: shows current connection info

**Press Enter** to return to main menu.

---

### 📶 [02] WiFi Jammer

**What it does:**  
Scans nearby WiFi networks and sends deauthentication packets to disconnect devices from a target network.

**How to use:**
```
Select Option → 02
Press Enter
```

**Steps inside tool:**
1. Tool scans and shows nearby networks
2. Enter the number of your target network
3. Tool begins jamming — press **CTRL+C** to stop

**What you will see:**
```
  Found 4 network(s):

  [01] SSID  : TargetNetwork
       BSSID : AA:BB:CC:DD:EE:FF  │  Signal: -45 dBm

  Enter number to target → 1

  [*] Targeting: TargetNetwork (AA:BB:CC:DD:EE:FF)
  [*] Sending deauth packets... CTRL+C to stop
```

**Requirements:**
- Root access
- Aircrack-ng installed (`pkg install aircrack-ng`)
- Monitor mode capable WiFi adapter

---

### 📧 [03] Email Information Gatherer

**What it does:**  
Collects detailed information about any email address including MX records, WHOIS data, and Gravatar profile.

**How to use:**
```
Select Option → 03
Press Enter
Enter email address → example@gmail.com
Press Enter
```

**What you will see:**
```
  [MX Records]
  mail exchanger = 10 gmail-smtp-in.l.google.com

  [WHOIS Info]
  Registrar: MarkMonitor Inc.
  Country: US
  Creation Date: 1995-08-13

  [✓] Gravatar found: https://gravatar.com/avatar/...
```

**Press Enter** to return to main menu.

---

### 🔍 [04] Account Finder by Email

**What it does:**  
Searches across multiple social platforms to find accounts linked to an email address.

**How to use:**
```
Select Option → 04
Press Enter
Enter email address → target@gmail.com
Press Enter
```

**What you will see:**
```
  [*] Searching accounts for: target@gmail.com

  [✓] Gravatar      — FOUND
  [✓] GitHub        — FOUND  → https://github.com/username
  [✗] Twitter/X     — Not found
  [✓] Instagram     — FOUND  → https://instagram.com/username
  [✗] TikTok        — Not found
  [✓] Reddit        — FOUND  → https://reddit.com/user/username

  [✓] Done. Found on 4 platform(s).
```

---

### 🎣 [05] Facebook Phishing Page

**What it does:**  
Creates a fake Facebook login page and generates a public link via ngrok.  
When someone enters their credentials, they are saved to your device.

**How to use:**
```
Select Option → 05
Press Enter
```

**What you will see:**
```
╔══════════════════════════════════════╗
║   FACEBOOK Phishing Page             ║
╚══════════════════════════════════════╝

  [*] Starting phishing server...

  ╔══════════════════════════════════════╗
  ║  PHISHING LINK READY                 ║
  ╠══════════════════════════════════════╣
  ║  Link: https://xxxx.ngrok.io         ║
  ╠══════════════════════════════════════╣
  ║  Credentials → /sdcard/FXA-DARK/     ║
  ╚══════════════════════════════════════╝

  [*] Waiting for victims... CTRL+C to stop
```

**When victim enters credentials:**
```
  [★ CREDENTIALS CAPTURED ★]

  Platform : FACEBOOK
  Username : victim@gmail.com
  Password : theirpassword
  IP       : 103.x.x.x
```

**Credentials saved to:**
```
/sdcard/FXA-DARK/credentials.txt
```

**Stop with:** `CTRL+C`  
**Press Enter** to return to main menu.

> **Same steps apply for tools 07, 08, 09, 10, 11**  
> (Instagram, TikTok, WhatsApp, Telegram, IMO)

---

### 💣 [06] Message Bomber

**What it does:**  
Sends multiple OTP/SMS requests to a target phone number.

**How to use:**
```
Select Option → 06
Press Enter
Enter phone number (with country code) → +8801XXXXXXXXX
Enter number of messages → 50
Enter delay between each (seconds) → 1
Press Enter
```

**What you will see:**
```
  [*] Bombing +8801XXXXXXXXX with 50 messages...

  [✓] Sent 47/100
```

**Stop with:** `CTRL+C`  
**Press Enter** to return to main menu.

---

### 📸 [12] Photo Capture

**What it does:**  
Takes a silent photo using the front or back camera and saves it to your device.

**How to use:**
```
Select Option → 12
Press Enter

  [1] Front Camera
  [2] Back Camera

Select → 1
Press Enter
```

**What you will see:**
```
  [*] Capturing from front camera...

  [✓] Photo saved!
  Path : /sdcard/FXA-DARK/captures/photo_front_20241201_143022.jpg
  Size : 2847392 bytes
```

**Requirements:**
- Termux:API app installed (from F-Droid)
- `pkg install termux-api` done
- Camera permission granted to Termux:API

---

### 🔄 [13] Install / Update Tool

**What it does:**  
Pulls the latest version of FXA-DARK from GitHub and updates all Python packages.

```
Select Option → 13
Press Enter
```

**What you will see:**
```
  [*] Pulling latest from GitHub...

  [✓] Update successful!
  [✓] Dependencies refreshed.
```

---

### ℹ️ [14] Project Information

**What it does:**  
Shows full project details including version, author, language, and GitHub link.

```
Select Option → 14
Press Enter
```

---

### 🚪 [00] Exit

**What it does:**  
Closes FXA-DARK and returns to normal Termux terminal.

```
Select Option → 00
Press Enter
```

---

## 🔄 Update FXA-DARK

### Method A — From inside the tool menu:
```
Select Option → 13
```

### Method B — Manual update from Termux:
```bash
cd ~/FXA-DARK
bash update.sh
```

### Method C — Git pull directly:
```bash
cd ~/FXA-DARK
git pull origin main
pip install -r requirements.txt --break-system-packages
```

---

## 📁 File Structure

```
FXA-DARK/
│
├── 📄 main.py              ← Main launcher (run this)
├── 📄 config.py            ← Project settings & paths
├── 📄 requirements.txt     ← Python package list
├── 📄 install.sh           ← Full auto-installer
├── 📄 run.sh               ← Quick launch script
├── 📄 update.sh            ← GitHub updater
├── 📄 README.md            ← This file
│
└── 📁 modules/
    ├── 📄 __init__.py          ← Package init
    ├── 📄 wifi_password.py     ← Tool 01
    ├── 📄 wifi_jammer.py       ← Tool 02
    ├── 📄 email_info.py        ← Tool 03
    ├── 📄 account_finder.py    ← Tool 04
    ├── 📄 phishing.py          ← Tools 05, 07-11
    ├── 📄 message_bomb.py      ← Tool 06
    └── 📄 photo_capture.py     ← Tool 12
```

**Auto-created folders on first run:**
```
/sdcard/FXA-DARK/
├── captures/           ← Saved photos go here
├── logs/               ← Log files
└── credentials.txt     ← Captured phishing credentials
```

---

## 🛠 Troubleshooting

---

### ❌ Problem: `python: command not found`
**Fix:**
```bash
pkg install python -y
```

---

### ❌ Problem: `git: command not found`
**Fix:**
```bash
pkg install git -y
```

---

### ❌ Problem: `ModuleNotFoundError: No module named 'flask'` or any module
**Fix:**
```bash
pip install fastapi uvicorn requests pyngrok pillow --break-system-packages
```

---

### ❌ Problem: ngrok error when starting phishing
**Fix:**
1. Go to [ngrok.com](https://ngrok.com) and create a **free account**
2. Copy your **Authtoken** from the dashboard
3. Run this command in Termux:
```bash
ngrok config add-authtoken YOUR_TOKEN_HERE
```
4. Run the tool again

---

### ❌ Problem: `termux-camera-photo: command not found`
**Fix:**
```bash
pkg install termux-api -y
```
Also install **Termux:API** app from F-Droid on your phone.

---

### ❌ Problem: Storage not accessible
**Fix:**
```bash
termux-setup-storage
```
Tap **Allow** when popup appears. Then restart Termux.

---

### ❌ Problem: WiFi Jammer not working
**Fix:**
- Root access is required
- Install aircrack-ng: `pkg install aircrack-ng`
- Some phones need a custom kernel with monitor mode support

---

### ❌ Problem: `SyntaxError` when running
**Fix:**
```bash
rm ~/rakib_fxa_999.py
cd ~/FXA-DARK
python main.py
```
Make sure you are running `main.py` inside the FXA-DARK folder.

---

### ❌ Problem: Permission denied on scripts
**Fix:**
```bash
chmod +x install.sh run.sh update.sh
bash install.sh
```

---

## ⚠️ Important Notes

```
╔══════════════════════════════════════════════════════════╗
║                  ⚠️  DISCLAIMER                           ║
╠══════════════════════════════════════════════════════════╣
║                                                          ║
║  FXA-DARK is built for EDUCATIONAL PURPOSES ONLY.        ║
║                                                          ║
║  • Only use on devices and networks you OWN              ║
║  • Do not use against others without permission          ║
║  • The author is not responsible for any misuse          ║
║  • Phishing attacks are illegal in most countries        ║
║  • WiFi jamming is illegal in many regions               ║
║                                                          ║
║  USE RESPONSIBLY. KNOW YOUR LOCAL LAWS.                  ║
║                                                          ║
╚══════════════════════════════════════════════════════════╝
```

---

## 📊 Quick Command Reference

```bash
# Install from scratch
git clone https://github.com/ashikurfxa-tech/FXA-DARK.git
cd FXA-DARK && bash install.sh

# Run the tool
bash run.sh
# OR
python main.py

# Update tool
bash update.sh

# Check Python version
python --version

# Install missing packages
pip install -r requirements.txt --break-system-packages

# Allow storage
termux-setup-storage

# Add ngrok token
ngrok config add-authtoken YOUR_TOKEN
```

---

## 🌐 GitHub

```
https://github.com/ashikurfxa-tech/FXA-DARK.git
```

**Push your changes:**
```bash
cd ~/FXA-DARK
git add .
git commit -m "update"
git push origin main
```

**Clone fresh copy:**
```bash
git clone https://github.com/ashikurfxa-tech/FXA-DARK.git
```

---

## 👤 Author

```
╔══════════════════════════════════════════════════════════╗
║                                                          ║
║   Name    :  ASHIKUR FXA                                 ║
║   Project :  FXA-DARK v1.0                               ║
║   GitHub  :  github.com/ashikurfxa-tech                  ║
║   Platform:  Termux Android                              ║
║   Language:  Python 3                                    ║
║                                                          ║
╚══════════════════════════════════════════════════════════╝
```

---

<div align="center">

```
  ═══════════════════════════════════════════
  ║   🦅  FXA-DARK  v1.0  — STAY SHARP      ║
  ═══════════════════════════════════════════
```

**Built with 🖤 for Termux Android**

⭐ Star this repo if you found it useful ⭐

</div>

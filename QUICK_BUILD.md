# ⚡ Quick Build Guide - 5 Minutes!

## 🚀 Build Installer in 3 Steps

### Step 1: Install Tools (One-time)
```cmd
pip install pyinstaller
```

Download Inno Setup: https://jrsoftware.org/isdl.php

### Step 2: Build EXE
```cmd
python build_exe.py
```
Wait 2-3 minutes. Output: `dist/Gemy.exe`

### Step 3: Create Installer
1. Open Inno Setup Compiler
2. File → Open → `installer_script.iss`
3. Build → Compile
4. Done! Output: `installer/GemySetup.exe`

---

## 🎯 What You Get

**GemySetup.exe** - Professional Windows installer that:
- ✅ Installs Gemy to Program Files
- ✅ Creates desktop shortcut
- ✅ Adds to Windows startup
- ✅ Auto-enables wake word
- ✅ Ready to use immediately

---

## 📦 Share the Installer

**File**: `installer/GemySetup.exe` (~50-100 MB)

**Users just**:
1. Run GemySetup.exe
2. Click Install
3. Launch Gemy
4. Say "Hey Gemy"!

---

## 🎉 Features After Install

- Starts automatically with Windows
- Wake word enabled by default
- No manual setup needed
- Just say "Hey Gemy" anytime!

---

## 🐛 Quick Fixes

**Build fails?**
```cmd
pip install --upgrade pyinstaller
pip install -r requirements.txt
```

**Inno Setup not found?**
- Download from: https://jrsoftware.org/isdl.php
- Install with default settings

**Want to test without installer?**
```cmd
dist\Gemy.exe
```

---

## 📝 Full Guide

See `BUILD_INSTALLER_GUIDE.md` for complete instructions.

---

**That's it! Build once, install anywhere!** 🚀

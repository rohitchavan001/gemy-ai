# 🚀 Build Gemy AI Assistant Installer

Complete guide to create a professional Windows installer for Gemy.

---

## 📋 Prerequisites

### 1. Install PyInstaller
```cmd
pip install pyinstaller
```

### 2. Install Inno Setup (for installer)
Download from: https://jrsoftware.org/isdl.php
- Download: `innosetup-6.x.x.exe`
- Install with default settings

### 3. (Optional) Create Icon
- Create `gemy_icon.ico` (256x256 pixels)
- Or use default Windows icon

---

## 🔨 Step 1: Build EXE

### Option A: Using Build Script (Recommended)
```cmd
python build_exe.py
```

### Option B: Manual Build
```cmd
pyinstaller --name=Gemy --onefile --windowed ui_app_autostart.py
```

**Output**: `dist/Gemy.exe` (single executable file)

---

## 📦 Step 2: Create Installer

### Using Inno Setup:

1. **Open Inno Setup Compiler**
2. **File → Open** → Select `installer_script.iss`
3. **Build → Compile**
4. **Wait for completion**

**Output**: `installer/GemySetup.exe`

---

## ✅ Step 3: Test Installer

### Install:
1. Run `GemySetup.exe`
2. Follow installation wizard
3. Choose options:
   - ✅ Create desktop shortcut
   - ✅ Start with Windows
4. Click Install
5. Launch Gemy

### Test Features:
1. App opens automatically
2. Wake word activates (wait 2 seconds)
3. Say "Hey Gemy"
4. Ask a question
5. Verify response

---

## 🎯 What the Installer Does

### During Installation:
1. ✅ Copies Gemy.exe to Program Files
2. ✅ Creates Start Menu shortcut
3. ✅ Creates Desktop shortcut (optional)
4. ✅ Adds to Windows Startup (optional)
5. ✅ Copies documentation files

### After Installation:
1. ✅ Gemy starts automatically with Windows
2. ✅ Wake word enabled automatically
3. ✅ No need to run manually
4. ✅ Just say "Hey Gemy" anytime!

---

## 🔧 Installer Features

### Professional Installation:
- Modern wizard interface
- Custom icon
- Progress bar
- Uninstaller included

### Startup Integration:
- Adds to Windows Registry
- Starts with Windows login
- Runs in background
- Always ready

### Clean Uninstall:
- Removes all files
- Removes registry entries
- Removes shortcuts
- Complete cleanup

---

## 📁 File Structure After Install

```
C:\Program Files\Gemy\
├── Gemy.exe                 - Main application
├── README.md                - Documentation
├── FEATURES.md              - Features list
└── WAKE_WORD_GUIDE.md       - Wake word guide

Start Menu:
├── Gemy AI Assistant        - Launch app
└── Uninstall Gemy          - Remove app

Desktop:
└── Gemy AI Assistant        - Quick launch

Registry:
HKCU\Software\Microsoft\Windows\CurrentVersion\Run
└── Gemy AI Assistant = "C:\Program Files\Gemy\Gemy.exe"
```

---

## 🎯 Distribution

### Share Your Installer:

**File**: `GemySetup.exe` (size: ~50-100 MB)

**Share via**:
- USB drive
- Cloud storage (Google Drive, Dropbox)
- Email (if size permits)
- File sharing services

**Recipients need**:
- Windows 10/11
- Microphone (for voice)
- Internet connection (for AI)

---

## 🚀 User Installation Steps

### For End Users:

1. **Download** `GemySetup.exe`
2. **Run** the installer
3. **Follow** the wizard
4. **Check** "Start with Windows"
5. **Click** Install
6. **Launch** Gemy
7. **Wait** 2 seconds for wake word
8. **Say** "Hey Gemy"
9. **Enjoy!**

---

## ⚙️ Advanced Options

### Build with Custom Settings:

Edit `build_exe.py`:
```python
# Change app name
'--name=MyCustomName',

# Add custom icon
'--icon=my_icon.ico',

# Include additional files
'--add-data=myfile.txt;.',
```

### Customize Installer:

Edit `installer_script.iss`:
```ini
; Change app name
#define MyAppName "My Custom Name"

; Change publisher
#define MyAppPublisher "My Company"

; Change install location
DefaultDirName={autopf}\MyApp
```

---

## 🐛 Troubleshooting

### Build Errors:

**"Module not found"**:
```cmd
pip install <missing-module>
```

**"Icon not found"**:
- Remove `--icon` line from build script
- Or create `gemy_icon.ico`

**"Hidden import error"**:
- Add to `--hidden-import` list in build script

### Installer Errors:

**"Inno Setup not found"**:
- Install Inno Setup from official website
- Add to PATH

**"File not found"**:
- Build EXE first (`python build_exe.py`)
- Check `dist/Gemy.exe` exists

### Runtime Errors:

**"DLL not found"**:
- Install Visual C++ Redistributable
- Download from Microsoft

**"Microphone not working"**:
- Check Windows microphone permissions
- Settings → Privacy → Microphone

---

## 📊 File Sizes

**EXE**: ~40-80 MB (single file)
**Installer**: ~50-100 MB (compressed)
**Installed**: ~100-150 MB (with dependencies)

---

## 🎉 Success!

After following these steps, you'll have:

✅ Professional Windows installer
✅ Auto-start with Windows
✅ Wake word enabled automatically
✅ Desktop shortcut
✅ Start menu entry
✅ Clean uninstaller
✅ Ready to distribute!

---

## 🚀 Quick Commands

```cmd
# Build EXE
python build_exe.py

# Test EXE
dist\Gemy.exe

# Build Installer (in Inno Setup)
# File → Open → installer_script.iss
# Build → Compile

# Test Installer
installer\GemySetup.exe

# Add to startup manually
python add_to_startup.py
```

---

## 📝 Notes

- **First run**: May take 10-20 seconds to start
- **Antivirus**: May flag as unknown (normal for PyInstaller)
- **Permissions**: Needs microphone access
- **Internet**: Required for AI features
- **Updates**: Rebuild and redistribute new installer

---

## 🎯 Distribution Checklist

Before sharing:
- ✅ Test on clean Windows machine
- ✅ Verify wake word works
- ✅ Check all features
- ✅ Test uninstaller
- ✅ Include documentation
- ✅ Add API key instructions

---

**Your Gemy AI Assistant is now ready for distribution!** 🎉

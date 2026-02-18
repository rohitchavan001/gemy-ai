"""
Build Gemy AI Assistant as standalone EXE with installer
"""
import PyInstaller.__main__
import os
import shutil

# Clean previous builds
if os.path.exists('build'):
    shutil.rmtree('build')
if os.path.exists('dist'):
    shutil.rmtree('dist')

print("🔨 Building Gemy AI Assistant EXE...")

# PyInstaller configuration
PyInstaller.__main__.run([
    'ui_app_autostart.py',          # Auto-start version
    '--name=Gemy',                  # EXE name
    '--onefile',                    # Single EXE file
    '--windowed',                   # No console window
    # '--icon=gemy_icon.ico',       # Icon (uncomment if you have icon)
    
    # Add all Python files
    '--add-data=ui_app.py;.',
    '--add-data=chat_app.py;.',
    '--add-data=command_handler.py;.',
    '--add-data=laptop_control.py;.',
    '--add-data=advanced_features.py;.',
    '--add-data=productivity_tracker.py;.',
    '--add-data=email_manager.py;.',
    '--add-data=music_controller.py;.',
    '--add-data=habit_tracker.py;.',
    '--add-data=wake_word_detector.py;.',
    
    # Add templates and static folders
    '--add-data=templates;templates',
    '--add-data=static;static',
    
    # Hidden imports
    '--hidden-import=pyttsx3',
    '--hidden-import=pyttsx3.drivers',
    '--hidden-import=pyttsx3.drivers.sapi5',
    '--hidden-import=speech_recognition',
    '--hidden-import=pyaudio',
    '--hidden-import=groq',
    '--hidden-import=psutil',
    '--hidden-import=pyautogui',
    '--hidden-import=pyperclip',
    '--hidden-import=requests',
    '--hidden-import=PIL',
    '--hidden-import=flask',
    '--hidden-import=flask_cors',
    
    # Exclude unnecessary modules
    '--exclude-module=matplotlib',
    '--exclude-module=numpy',
    '--exclude-module=pandas',
    
    # Clean build
    '--clean',
    
    # Optimize
    '--optimize=2',
])

print("✅ EXE built successfully!")
print("📁 Location: dist/Gemy.exe")
print("\n🎉 Now run: python create_installer.py")

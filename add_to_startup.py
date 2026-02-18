"""
Add Gemy to Windows Startup
Runs automatically when Windows starts
"""
import os
import sys
import winreg as reg
from pathlib import Path

def add_to_startup():
    """Add Gemy to Windows startup"""
    try:
        # Get the path to the EXE
        if getattr(sys, 'frozen', False):
            # Running as EXE
            exe_path = sys.executable
        else:
            # Running as script - use the dist folder
            exe_path = os.path.join(os.path.dirname(__file__), 'dist', 'Gemy.exe')
        
        # Registry key for startup
        key_path = r"Software\Microsoft\Windows\CurrentVersion\Run"
        
        # Open registry key
        key = reg.OpenKey(reg.HKEY_CURRENT_USER, key_path, 0, reg.KEY_SET_VALUE)
        
        # Add Gemy to startup
        reg.SetValueEx(key, "Gemy AI Assistant", 0, reg.REG_SZ, exe_path)
        
        # Close registry key
        reg.CloseKey(key)
        
        print("✅ Gemy added to Windows startup!")
        print(f"📁 Path: {exe_path}")
        print("\n🎉 Gemy will now start automatically when Windows starts!")
        print("👂 Wake word will be enabled automatically")
        
        return True
    
    except Exception as e:
        print(f"❌ Error: {e}")
        return False

def remove_from_startup():
    """Remove Gemy from Windows startup"""
    try:
        key_path = r"Software\Microsoft\Windows\CurrentVersion\Run"
        key = reg.OpenKey(reg.HKEY_CURRENT_USER, key_path, 0, reg.KEY_SET_VALUE)
        
        try:
            reg.DeleteValue(key, "Gemy AI Assistant")
            print("✅ Gemy removed from Windows startup")
        except FileNotFoundError:
            print("ℹ️ Gemy was not in startup")
        
        reg.CloseKey(key)
        return True
    
    except Exception as e:
        print(f"❌ Error: {e}")
        return False

def check_startup():
    """Check if Gemy is in startup"""
    try:
        key_path = r"Software\Microsoft\Windows\CurrentVersion\Run"
        key = reg.OpenKey(reg.HKEY_CURRENT_USER, key_path, 0, reg.KEY_READ)
        
        try:
            value, _ = reg.QueryValueEx(key, "Gemy AI Assistant")
            print(f"✅ Gemy is in startup: {value}")
            reg.CloseKey(key)
            return True
        except FileNotFoundError:
            print("❌ Gemy is not in startup")
            reg.CloseKey(key)
            return False
    
    except Exception as e:
        print(f"❌ Error: {e}")
        return False

if __name__ == "__main__":
    print("=" * 50)
    print("  Gemy AI Assistant - Startup Manager")
    print("=" * 50)
    print("\n1. Add to startup")
    print("2. Remove from startup")
    print("3. Check startup status")
    print("4. Exit")
    
    choice = input("\nEnter choice (1-4): ")
    
    if choice == "1":
        add_to_startup()
    elif choice == "2":
        remove_from_startup()
    elif choice == "3":
        check_startup()
    else:
        print("Exiting...")

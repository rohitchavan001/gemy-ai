import os
import subprocess
import platform
import psutil
import webbrowser
from pathlib import Path

class LaptopController:
    def __init__(self):
        self.system = platform.system()
    
    def execute_command(self, command):
        """Execute laptop control commands"""
        command_lower = command.lower()
        
        # Brightness controls
        if "brightness" in command_lower:
            if "up" in command_lower or "increase" in command_lower:
                return self.brightness_up()
            elif "down" in command_lower or "decrease" in command_lower:
                return self.brightness_down()
        
        # Open applications
        elif "open" in command_lower:
            if "notepad" in command_lower:
                return self.open_notepad()
            elif "calculator" in command_lower or "calc" in command_lower:
                return self.open_calculator()
            elif "browser" in command_lower or "chrome" in command_lower or "edge" in command_lower:
                return self.open_browser()
            elif "explorer" in command_lower or "file" in command_lower:
                return self.open_file_explorer()
            elif "paint" in command_lower:
                return self.open_paint()
            elif "cmd" in command_lower or "command prompt" in command_lower:
                return self.open_cmd()
            elif "powershell" in command_lower:
                return self.open_powershell()
        
        # Search web
        elif "search" in command_lower or "google" in command_lower:
            query = command_lower.replace("search", "").replace("google", "").replace("for", "").strip()
            if query:
                return self.search_web(query)
        
        # System info
        elif "battery" in command_lower or "power" in command_lower:
            return self.get_battery_info()
        elif "cpu" in command_lower or "processor" in command_lower:
            return self.get_cpu_info()
        elif "memory" in command_lower or "ram" in command_lower:
            return self.get_memory_info()
        elif "disk" in command_lower or "storage" in command_lower:
            return self.get_disk_info()
        
        # Process management
        elif "close" in command_lower or "kill" in command_lower:
            if "notepad" in command_lower:
                return self.close_app("notepad.exe")
            elif "calculator" in command_lower or "calc" in command_lower:
                return self.close_app("CalculatorApp.exe")
            elif "chrome" in command_lower:
                return self.close_app("chrome.exe")
        
        # File operations
        elif "create file" in command_lower or "make file" in command_lower:
            return self.create_file(command)
        elif "create folder" in command_lower or "make folder" in command_lower:
            return self.create_folder(command)
        
        # System power
        elif "shutdown" in command_lower:
            return self.shutdown()
        elif "restart" in command_lower or "reboot" in command_lower:
            return self.restart()
        elif "sleep" in command_lower:
            return self.sleep()
        
        return None
    
    def brightness_up(self):
        return "Brightness control requires additional drivers"
    
    def brightness_down(self):
        return "Brightness control requires additional drivers"
    
    def open_notepad(self):
        if self.system == "Windows":
            try:
                subprocess.Popen(["notepad.exe"])
                return "✅ Opened Notepad"
            except Exception as e:
                return f"❌ Error opening Notepad: {str(e)}"
        return "Notepad not available on this system"
    
    def open_calculator(self):
        if self.system == "Windows":
            try:
                # Try modern Windows calculator (Windows 10/11)
                subprocess.Popen(["calc.exe"], shell=True)
                return "✅ Opened Calculator"
            except:
                try:
                    # Try alternative method for UWP apps
                    subprocess.Popen(["start", "calculator:"], shell=True)
                    return "✅ Opened Calculator"
                except:
                    return "❌ Calculator not available"
        return "Calculator not available on this system"
    
    def open_browser(self):
        if self.system == "Windows":
            try:
                # Try to open default browser
                webbrowser.open("https://www.google.com")
                return "✅ Opened browser"
            except:
                return "❌ Browser control not supported"
        return "Browser control not supported on this system"
    
    def shutdown(self):
        return "Shutdown command disabled for safety. Use system controls."
    
    def restart(self):
        return "Restart command disabled for safety. Use system controls."
    
    def sleep(self):
        if self.system == "Windows":
            subprocess.run(["rundll32.exe", "powrprof.dll,SetSuspendState", "0,1,0"])
            return "Putting system to sleep"
        return "Sleep not supported on this system"
    
    def open_file_explorer(self):
        if self.system == "Windows":
            subprocess.Popen(["explorer.exe"])
            return "Opened File Explorer"
        return "File Explorer not available"
    
    def open_paint(self):
        if self.system == "Windows":
            subprocess.Popen(["mspaint.exe"])
            return "Opened Paint"
        return "Paint not available"
    
    def open_cmd(self):
        if self.system == "Windows":
            subprocess.Popen(["cmd.exe"])
            return "Opened Command Prompt"
        return "CMD not available"
    
    def open_powershell(self):
        if self.system == "Windows":
            subprocess.Popen(["powershell.exe"])
            return "Opened PowerShell"
        return "PowerShell not available"
    
    def search_web(self, query):
        url = f"https://www.google.com/search?q={query.replace(' ', '+')}"
        webbrowser.open(url)
        return f"Searching for: {query}"
    
    def get_battery_info(self):
        try:
            battery = psutil.sensors_battery()
            if battery:
                percent = battery.percent
                plugged = "Plugged in" if battery.power_plugged else "On battery"
                return f"Battery: {percent}% - {plugged}"
            return "Battery info not available"
        except:
            return "Battery info not available"
    
    def get_cpu_info(self):
        try:
            cpu_percent = psutil.cpu_percent(interval=1)
            cpu_count = psutil.cpu_count()
            return f"CPU: {cpu_percent}% usage - {cpu_count} cores"
        except:
            return "CPU info not available"
    
    def get_memory_info(self):
        try:
            memory = psutil.virtual_memory()
            total_gb = memory.total / (1024**3)
            used_gb = memory.used / (1024**3)
            percent = memory.percent
            return f"RAM: {used_gb:.1f}GB / {total_gb:.1f}GB ({percent}% used)"
        except:
            return "Memory info not available"
    
    def get_disk_info(self):
        try:
            disk = psutil.disk_usage('C:\\')
            total_gb = disk.total / (1024**3)
            used_gb = disk.used / (1024**3)
            free_gb = disk.free / (1024**3)
            percent = disk.percent
            return f"Disk C: {used_gb:.1f}GB used / {total_gb:.1f}GB total ({free_gb:.1f}GB free) - {percent}% used"
        except:
            return "Disk info not available"
    
    def close_app(self, process_name):
        try:
            killed = False
            for proc in psutil.process_iter(['name']):
                if proc.info['name'].lower() == process_name.lower():
                    proc.kill()
                    killed = True
            if killed:
                return f"Closed {process_name}"
            return f"{process_name} is not running"
        except Exception as e:
            return f"Error closing {process_name}: {str(e)}"
    
    def create_file(self, command):
        try:
            # Extract filename from command
            parts = command.lower().split()
            if "called" in parts or "named" in parts:
                idx = parts.index("called") if "called" in parts else parts.index("named")
                filename = parts[idx + 1] if idx + 1 < len(parts) else "newfile.txt"
            else:
                filename = "newfile.txt"
            
            Path(filename).touch()
            return f"Created file: {filename}"
        except Exception as e:
            return f"Error creating file: {str(e)}"
    
    def create_folder(self, command):
        try:
            # Extract folder name from command
            parts = command.lower().split()
            if "called" in parts or "named" in parts:
                idx = parts.index("called") if "called" in parts else parts.index("named")
                foldername = parts[idx + 1] if idx + 1 < len(parts) else "newfolder"
            else:
                foldername = "newfolder"
            
            Path(foldername).mkdir(exist_ok=True)
            return f"Created folder: {foldername}"
        except Exception as e:
            return f"Error creating folder: {str(e)}"

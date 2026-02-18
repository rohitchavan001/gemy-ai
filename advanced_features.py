"""
Advanced Features for Gemy AI Assistant
"""

import os
import subprocess
import webbrowser
import pyperclip
import json
from datetime import datetime
import requests

class AdvancedFeatures:
    def __init__(self):
        self.clipboard_history = []
        self.reminders = []
        
    # ============ CLIPBOARD MANAGER ============
    def copy_to_clipboard(self, text):
        """Copy text to clipboard"""
        try:
            pyperclip.copy(text)
            self.clipboard_history.append({
                'text': text,
                'time': datetime.now().strftime("%H:%M:%S")
            })
            return f"✅ Copied to clipboard!"
        except:
            return "❌ Clipboard error"
    
    def get_clipboard(self):
        """Get clipboard content"""
        try:
            return pyperclip.paste()
        except:
            return None
    
    def show_clipboard_history(self):
        """Show recent clipboard history"""
        if not self.clipboard_history:
            return "No clipboard history"
        
        result = "📋 Clipboard History:\n"
        for i, item in enumerate(self.clipboard_history[-5:], 1):
            result += f"{i}. [{item['time']}] {item['text'][:50]}...\n"
        return result
    
    # ============ QUICK NOTES ============
    def save_note(self, note):
        """Save a quick note"""
        try:
            with open("gemy_notes.txt", "a", encoding="utf-8") as f:
                timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                f.write(f"[{timestamp}] {note}\n")
            return "✅ Note saved!"
        except Exception as e:
            return f"❌ Error: {e}"
    
    def read_notes(self):
        """Read all notes"""
        try:
            if os.path.exists("gemy_notes.txt"):
                with open("gemy_notes.txt", "r", encoding="utf-8") as f:
                    notes = f.read()
                return notes if notes else "No notes yet"
            return "No notes yet"
        except:
            return "Error reading notes"
    
    # ============ SCREENSHOT ============
    def take_screenshot(self, filename=None):
        """Take a screenshot"""
        try:
            import pyautogui
            if not filename:
                filename = f"screenshot_{datetime.now().strftime('%Y%m%d_%H%M%S')}.png"
            pyautogui.screenshot(filename)
            return f"✅ Screenshot saved: {filename}"
        except ImportError:
            return "❌ Install pyautogui: pip install pyautogui"
        except Exception as e:
            return f"❌ Error: {e}"
    
    # ============ QUICK CALCULATIONS ============
    def calculate(self, expression):
        """Safe calculator"""
        try:
            # Remove dangerous functions
            safe_dict = {
                '__builtins__': {},
                'abs': abs, 'round': round, 'min': min, 'max': max,
                'sum': sum, 'pow': pow
            }
            result = eval(expression, safe_dict)
            return f"= {result}"
        except Exception as e:
            return f"❌ Invalid expression: {e}"
    
    # ============ WEATHER ============
    def get_weather(self, city="London"):
        """Get weather (requires API key)"""
        try:
            # Free weather API
            url = f"https://wttr.in/{city}?format=3"
            response = requests.get(url, timeout=5)
            return response.text.strip()
        except:
            return "❌ Weather service unavailable"
    
    # ============ QUICK SEARCH ============
    def search_google(self, query):
        """Search Google"""
        url = f"https://www.google.com/search?q={query.replace(' ', '+')}"
        webbrowser.open(url)
        return f"🔍 Searching Google for: {query}"
    
    def search_youtube(self, query):
        """Search YouTube"""
        url = f"https://www.youtube.com/results?search_query={query.replace(' ', '+')}"
        webbrowser.open(url)
        return f"🎥 Searching YouTube for: {query}"
    
    def search_wikipedia(self, query):
        """Search Wikipedia"""
        url = f"https://en.wikipedia.org/wiki/{query.replace(' ', '_')}"
        webbrowser.open(url)
        return f"📚 Opening Wikipedia: {query}"
    
    # ============ TIMER & REMINDERS ============
    def set_timer(self, seconds, message="Timer"):
        """Set a timer"""
        import threading
        import time
        
        def timer_thread():
            time.sleep(seconds)
            # Play sound or show notification
            print(f"⏰ {message}")
            try:
                import winsound
                winsound.Beep(1000, 1000)
            except:
                pass
        
        threading.Thread(target=timer_thread, daemon=True).start()
        return f"⏰ Timer set for {seconds} seconds: {message}"
    
    # ============ FILE OPERATIONS ============
    def list_files(self, directory="."):
        """List files in directory"""
        try:
            files = os.listdir(directory)
            result = f"📁 Files in {directory}:\n"
            for f in files[:20]:  # Limit to 20
                result += f"  • {f}\n"
            return result
        except Exception as e:
            return f"❌ Error: {e}"
    
    def read_file(self, filename):
        """Read file content"""
        try:
            with open(filename, 'r', encoding='utf-8') as f:
                content = f.read(1000)  # First 1000 chars
            return content
        except Exception as e:
            return f"❌ Error: {e}"
    
    # ============ SYSTEM SHORTCUTS ============
    def lock_computer(self):
        """Lock Windows"""
        try:
            subprocess.run(["rundll32.exe", "user32.dll,LockWorkStation"])
            return "🔒 Computer locked"
        except:
            return "❌ Cannot lock"
    
    def empty_recycle_bin(self):
        """Empty recycle bin"""
        try:
            import winshell
            winshell.recycle_bin().empty(confirm=False, show_progress=False)
            return "🗑️ Recycle bin emptied"
        except ImportError:
            return "❌ Install winshell: pip install winshell"
        except Exception as e:
            return f"❌ Error: {e}"
    
    # ============ QUICK TRANSLATIONS ============
    def translate_text(self, text, to_lang="es"):
        """Quick translation using free API"""
        try:
            from googletrans import Translator
            translator = Translator()
            result = translator.translate(text, dest=to_lang)
            return f"🌐 Translation ({to_lang}): {result.text}"
        except ImportError:
            return "❌ Install googletrans: pip install googletrans==4.0.0-rc1"
        except Exception as e:
            return f"❌ Error: {e}"
    
    # ============ QUICK FACTS ============
    def get_random_fact(self):
        """Get random fact"""
        try:
            response = requests.get("https://uselessfacts.jsph.pl/random.json?language=en", timeout=5)
            data = response.json()
            return f"💡 {data['text']}"
        except:
            return "❌ Cannot fetch fact"
    
    def get_joke(self):
        """Get random joke"""
        try:
            response = requests.get("https://official-joke-api.appspot.com/random_joke", timeout=5)
            data = response.json()
            return f"😄 {data['setup']}\n\n{data['punchline']}"
        except:
            return "❌ Cannot fetch joke"
    
    # ============ PRODUCTIVITY ============
    def pomodoro_timer(self):
        """Start 25-minute Pomodoro timer"""
        return self.set_timer(25 * 60, "Pomodoro complete! Take a break.")
    
    def break_timer(self):
        """Start 5-minute break timer"""
        return self.set_timer(5 * 60, "Break over! Back to work.")
    
    # ============ QUICK COMMANDS ============
    def execute_command(self, command):
        """Execute advanced command"""
        cmd = command.lower()
        
        # Clipboard
        if "copy" in cmd and "clipboard" in cmd:
            text = cmd.replace("copy", "").replace("clipboard", "").strip()
            return self.copy_to_clipboard(text)
        elif "clipboard history" in cmd:
            return self.show_clipboard_history()
        elif "paste" in cmd or "clipboard" in cmd:
            content = self.get_clipboard()
            return f"📋 Clipboard: {content}"
        
        # Notes
        elif "save note" in cmd or "take note" in cmd:
            note = cmd.replace("save note", "").replace("take note", "").strip()
            return self.save_note(note)
        elif "read notes" in cmd or "show notes" in cmd:
            return self.read_notes()
        
        # Screenshot
        elif "screenshot" in cmd or "screen capture" in cmd:
            return self.take_screenshot()
        
        # Calculator
        elif "calculate" in cmd or "calc" in cmd:
            expr = cmd.replace("calculate", "").replace("calc", "").strip()
            return self.calculate(expr)
        
        # Weather
        elif "weather" in cmd:
            city = cmd.replace("weather", "").replace("in", "").strip()
            return self.get_weather(city if city else "London")
        
        # Search
        elif "search google" in cmd or "google" in cmd:
            query = cmd.replace("search google", "").replace("google", "").strip()
            return self.search_google(query)
        elif "search youtube" in cmd or "youtube" in cmd:
            query = cmd.replace("search youtube", "").replace("youtube", "").strip()
            return self.search_youtube(query)
        elif "wikipedia" in cmd or "wiki" in cmd:
            query = cmd.replace("wikipedia", "").replace("wiki", "").strip()
            return self.search_wikipedia(query)
        
        # Timer
        elif "timer" in cmd or "remind me" in cmd:
            # Extract seconds
            import re
            match = re.search(r'(\d+)\s*(second|minute|hour)', cmd)
            if match:
                value = int(match.group(1))
                unit = match.group(2)
                seconds = value * (60 if unit == "minute" else 3600 if unit == "hour" else 1)
                return self.set_timer(seconds, "Timer complete!")
        
        # Pomodoro
        elif "pomodoro" in cmd:
            return self.pomodoro_timer()
        elif "break" in cmd and "timer" in cmd:
            return self.break_timer()
        
        # Files
        elif "list files" in cmd:
            return self.list_files()
        elif "read file" in cmd:
            filename = cmd.replace("read file", "").strip()
            return self.read_file(filename)
        
        # System
        elif "lock computer" in cmd or "lock pc" in cmd:
            return self.lock_computer()
        elif "empty recycle bin" in cmd or "empty trash" in cmd:
            return self.empty_recycle_bin()
        
        # Fun
        elif "random fact" in cmd or "tell me a fact" in cmd:
            return self.get_random_fact()
        elif "joke" in cmd:
            return self.get_joke()
        
        return None

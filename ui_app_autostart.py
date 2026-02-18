"""
Gemy AI Assistant - Auto-start version with wake word enabled
This version automatically enables wake word detection on startup
"""
import tkinter as tk
from tkinter import scrolledtext, messagebox, ttk
import threading
from chat_app import ChatApp
from laptop_control import LaptopController
from wake_word_detector import WakeWordDetector
import pyttsx3
import speech_recognition as sr
from datetime import datetime
import sys
import os

# Import the main UI class
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ui_app import GemyModernUI

class GemyAutoStart(GemyModernUI):
    """Extended version that auto-enables wake word"""
    
    def __init__(self):
        super().__init__()
        
        # Auto-enable wake word after UI is ready
        self.window.after(2000, self.auto_enable_wake_word)
    
    def auto_enable_wake_word(self):
        """Automatically enable wake word detection"""
        if not self.wake_word_active:
            self.toggle_wake_word()
            self._add_message("assistant", "🚀 Gemy is ready! Say 'Hey Gemy' anytime to start.")
            if self.auto_speak:
                self.speak("Gemy is ready. Say Hey Gemy anytime.")

if __name__ == "__main__":
    app = GemyAutoStart()
    app.run()

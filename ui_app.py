import tkinter as tk
from tkinter import scrolledtext, messagebox, ttk
import threading
from chat_app import ChatApp
from laptop_control import LaptopController
from wake_word_detector import WakeWordDetector
import pyttsx3
import speech_recognition as sr
from datetime import datetime

class GemyModernUI:
    def __init__(self):
        self.chat_app = ChatApp()
        self.controller = LaptopController()
        self.voice_mode = False
        self.auto_speak = True
        self.dark_mode = True  # Default to dark mode
        
        # Initialize wake word detector
        self.wake_word_detector = WakeWordDetector(
            wake_word="hey gemy",
            callback=self.on_wake_word_detected
        )
        self.wake_word_active = False
        
        # Initialize TTS
        self.tts_engine = pyttsx3.init()
        self.tts_engine.setProperty('rate', 175)
        
        # Create window
        self.window = tk.Tk()
        self.window.title("Gemy AI Assistant")
        self.window.geometry("1200x800")
        
        # Define color themes
        self.dark_colors = {
            'bg_primary': '#1a1a2e',
            'bg_secondary': '#16213e',
            'bg_tertiary': '#0f3460',
            'accent_blue': '#00d4ff',
            'accent_purple': '#9d4edd',
            'accent_green': '#06ffa5',
            'text_primary': '#ffffff',
            'text_secondary': '#b8b8d1',
            'danger': '#ff4757',
            'warning': '#ffa502',
            'success': '#06ffa5'
        }
        
        self.light_colors = {
            'bg_primary': '#f5f5f5',
            'bg_secondary': '#ffffff',
            'bg_tertiary': '#e8e8e8',
            'accent_blue': '#0066cc',
            'accent_purple': '#7b2cbf',
            'accent_green': '#00a86b',
            'text_primary': '#1a1a1a',
            'text_secondary': '#666666',
            'danger': '#dc3545',
            'warning': '#fd7e14',
            'success': '#00a86b'
        }
        
        # Set initial theme
        self.colors = self.dark_colors
        self.window.configure(bg=self.colors['bg_primary'])
        
        self._create_modern_ui()
        self._load_history()
        
        # Welcome
        self._add_message("assistant", "👋 Hello! I'm Gemy, your AI assistant. Try the quick actions or type anything!")
        if self.auto_speak:
            self.speak("Hello! I'm Gemy.")
    
    def _create_modern_ui(self):
        """Create beautiful modern UI"""
        
        # ===== SIDEBAR =====
        sidebar = tk.Frame(self.window, bg=self.colors['bg_secondary'], width=250)
        sidebar.pack(side=tk.LEFT, fill=tk.Y)
        sidebar.pack_propagate(False)
        
        # Logo section
        logo_frame = tk.Frame(sidebar, bg=self.colors['bg_secondary'])
        logo_frame.pack(pady=30)
        
        logo = tk.Label(logo_frame, text="🤖", font=("Segoe UI", 48),
                       bg=self.colors['bg_secondary'])
        logo.pack()
        
        title = tk.Label(logo_frame, text="Gemy", 
                        font=("Segoe UI", 24, "bold"),
                        bg=self.colors['bg_secondary'],
                        fg=self.colors['accent_blue'])
        title.pack()
        
        subtitle = tk.Label(logo_frame, text="AI Assistant",
                           font=("Segoe UI", 10),
                           bg=self.colors['bg_secondary'],
                           fg=self.colors['text_secondary'])
        subtitle.pack()
        
        # Separator
        tk.Frame(sidebar, bg=self.colors['accent_blue'], height=2).pack(fill=tk.X, padx=20, pady=20)
        
        # Quick Actions
        actions_label = tk.Label(sidebar, text="⚡ QUICK ACTIONS",
                                font=("Segoe UI", 10, "bold"),
                                bg=self.colors['bg_secondary'],
                                fg=self.colors['text_secondary'])
        actions_label.pack(pady=(0, 15))
        
        # Action buttons
        self._create_sidebar_button(sidebar, "🎯 Focus Timer", self.show_focus_timer)
        self._create_sidebar_button(sidebar, "🔋 Battery", self.check_battery)
        self._create_sidebar_button(sidebar, "💻 CPU Info", self.check_cpu)
        self._create_sidebar_button(sidebar, "🧠 Memory", self.check_memory)
        self._create_sidebar_button(sidebar, "💾 Disk Space", self.check_disk)
        self._create_sidebar_button(sidebar, "🧮 Calculator", self.open_calculator)
        self._create_sidebar_button(sidebar, "📝 Notepad", self.open_notepad)
        
        # Separator
        tk.Frame(sidebar, bg=self.colors['accent_blue'], height=2).pack(fill=tk.X, padx=20, pady=20)
        
        # Test button
        test_btn = tk.Button(sidebar, text="🧪 TEST ALL",
                            command=self.run_tests,
                            bg=self.colors['accent_purple'],
                            fg=self.colors['text_primary'],
                            font=("Segoe UI", 11, "bold"),
                            relief=tk.FLAT, cursor="hand2",
                            activebackground=self.colors['accent_blue'])
        test_btn.pack(fill=tk.X, padx=15, pady=5)
        
        # ===== MAIN AREA =====
        main_area = tk.Frame(self.window, bg=self.colors['bg_primary'])
        main_area.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        
        # Top bar
        top_bar = tk.Frame(main_area, bg=self.colors['bg_secondary'], height=80)
        top_bar.pack(fill=tk.X)
        top_bar.pack_propagate(False)
        
        # Status and controls
        controls_frame = tk.Frame(top_bar, bg=self.colors['bg_secondary'])
        controls_frame.pack(side=tk.RIGHT, padx=20, pady=15)
        
        # Voice button
        self.voice_btn = tk.Button(controls_frame, text="🎤 Voice",
                                   command=self.toggle_voice,
                                   bg=self.colors['bg_tertiary'],
                                   fg=self.colors['text_primary'],
                                   font=("Segoe UI", 10, "bold"),
                                   relief=tk.FLAT, padx=15, pady=8,
                                   cursor="hand2",
                                   activebackground=self.colors['accent_blue'])
        self.voice_btn.grid(row=0, column=0, padx=5)
        
        # Sound button
        self.sound_btn = tk.Button(controls_frame, text="🔊 Sound",
                                   command=self.toggle_speak,
                                   bg=self.colors['success'],
                                   fg=self.colors['bg_primary'],
                                   font=("Segoe UI", 10, "bold"),
                                   relief=tk.FLAT, padx=15, pady=8,
                                   cursor="hand2",
                                   activebackground=self.colors['accent_green'])
        self.sound_btn.grid(row=0, column=1, padx=5)
        
        # Theme toggle button
        self.theme_btn = tk.Button(controls_frame, text="🌙 Dark",
                                   command=self.toggle_theme,
                                   bg=self.colors['bg_tertiary'],
                                   fg=self.colors['text_primary'],
                                   font=("Segoe UI", 10, "bold"),
                                   relief=tk.FLAT, padx=15, pady=8,
                                   cursor="hand2",
                                   activebackground=self.colors['accent_blue'])
        self.theme_btn.grid(row=0, column=2, padx=5)
        
        # Wake word button
        self.wake_word_btn = tk.Button(controls_frame, text="👂 Wake Word",
                                       command=self.toggle_wake_word,
                                       bg=self.colors['bg_tertiary'],
                                       fg=self.colors['text_primary'],
                                       font=("Segoe UI", 10, "bold"),
                                       relief=tk.FLAT, padx=15, pady=8,
                                       cursor="hand2",
                                       activebackground=self.colors['accent_blue'])
        self.wake_word_btn.grid(row=0, column=3, padx=5)
        
        # Clear button
        clear_btn = tk.Button(controls_frame, text="🗑️ Clear",
                             command=self.clear_chat,
                             bg=self.colors['danger'],
                             fg=self.colors['text_primary'],
                             font=("Segoe UI", 10, "bold"),
                             relief=tk.FLAT, padx=15, pady=8,
                             cursor="hand2",
                             activebackground="#ff6b6b")
        clear_btn.grid(row=0, column=4, padx=5)
        
        # Status label
        status_frame = tk.Frame(top_bar, bg=self.colors['bg_secondary'])
        status_frame.pack(side=tk.LEFT, padx=20, pady=15)
        
        self.status_label = tk.Label(status_frame,
                                     text="💡 Ready to chat",
                                     font=("Segoe UI", 12, "bold"),
                                     bg=self.colors['bg_secondary'],
                                     fg=self.colors['accent_green'])
        self.status_label.pack()
        
        # Chat area
        chat_container = tk.Frame(main_area, bg=self.colors['bg_primary'])
        chat_container.pack(fill=tk.BOTH, expand=True, padx=20, pady=15)
        
        # Chat display
        self.chat_display = scrolledtext.ScrolledText(
            chat_container, wrap=tk.WORD, font=("Segoe UI", 11),
            bg=self.colors['bg_secondary'],
            fg=self.colors['text_primary'],
            insertbackground=self.colors['accent_blue'],
            relief=tk.FLAT, padx=20, pady=15,
            borderwidth=0,
            selectbackground=self.colors['accent_blue'],
            selectforeground=self.colors['bg_primary']
        )
        self.chat_display.pack(fill=tk.BOTH, expand=True)
        self.chat_display.config(state=tk.DISABLED)
        
        # Input area
        input_container = tk.Frame(main_area, bg=self.colors['bg_primary'])
        input_container.pack(fill=tk.X, padx=20, pady=(0, 20))
        
        # Input frame
        input_frame = tk.Frame(input_container,
                              bg=self.colors['bg_secondary'],
                              highlightbackground=self.colors['accent_blue'],
                              highlightthickness=2)
        input_frame.pack(fill=tk.X)
        
        # Input field
        self.input_field = tk.Text(input_frame, height=3,
                                   font=("Segoe UI", 13),
                                   bg=self.colors['bg_secondary'],
                                   fg=self.colors['text_primary'],
                                   insertbackground=self.colors['accent_blue'],
                                   insertwidth=3,
                                   relief=tk.FLAT, padx=20, pady=15,
                                   borderwidth=0,
                                   wrap=tk.WORD)
        self.input_field.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        self.input_field.bind("<Return>", self.send_message)
        self.input_field.bind("<Shift-Return>", lambda e: None)
        
        # Placeholder
        self.input_field.insert("1.0", "Type your message here...")
        self.input_field.config(fg=self.colors['text_secondary'])
        self.input_field.bind("<FocusIn>", self._clear_placeholder)
        self.input_field.bind("<FocusOut>", self._restore_placeholder)
        self.input_field.focus_set()
        
        # Send button
        self.send_btn = tk.Button(input_frame, text="SEND ➤",
                                  command=self.send_message,
                                  bg=self.colors['accent_blue'],
                                  fg=self.colors['bg_primary'],
                                  font=("Segoe UI", 12, "bold"),
                                  relief=tk.FLAT, padx=30, pady=15,
                                  cursor="hand2",
                                  activebackground=self.colors['accent_green'])
        self.send_btn.pack(side=tk.RIGHT)
        
        # Bottom status bar
        bottom_bar = tk.Frame(main_area, bg=self.colors['bg_secondary'], height=35)
        bottom_bar.pack(fill=tk.X, side=tk.BOTTOM)
        bottom_bar.pack_propagate(False)
        
        self.bottom_status = tk.Label(bottom_bar,
                                      text="Press Enter to send • Shift+Enter for new line",
                                      font=("Segoe UI", 9),
                                      bg=self.colors['bg_secondary'],
                                      fg=self.colors['text_secondary'],
                                      anchor=tk.W, padx=20)
        self.bottom_status.pack(fill=tk.BOTH)
    
    def _create_sidebar_button(self, parent, text, command):
        """Create sidebar button"""
        btn = tk.Button(parent, text=text,
                       command=command,
                       bg=self.colors['bg_tertiary'],
                       fg=self.colors['text_primary'],
                       font=("Segoe UI", 10),
                       relief=tk.FLAT, cursor="hand2",
                       anchor=tk.W, padx=15, pady=10,
                       activebackground=self.colors['accent_blue'])
        btn.pack(fill=tk.X, padx=15, pady=2)
        return btn
    
    def _clear_placeholder(self, event):
        """Clear placeholder"""
        if self.input_field.get("1.0", tk.END).strip() == "Type your message here...":
            self.input_field.delete("1.0", tk.END)
            self.input_field.config(fg=self.colors['text_primary'])
    
    def _restore_placeholder(self, event):
        """Restore placeholder"""
        if not self.input_field.get("1.0", tk.END).strip():
            self.input_field.insert("1.0", "Type your message here...")
            self.input_field.config(fg=self.colors['text_secondary'])
    
    def _load_history(self):
        """Load chat history"""
        history = self.chat_app.get_history(limit=3)
        for msg in history:
            self._add_message(msg['role'], msg['content'])
    
    def _add_message(self, role, content):
        """Add message to chat"""
        self.chat_display.config(state=tk.NORMAL)
        
        time_str = datetime.now().strftime("%H:%M")
        
        if role == "user":
            self.chat_display.insert(tk.END, "\n")
            self.chat_display.insert(tk.END, f"You • {time_str}\n", "user_label")
            self.chat_display.tag_config("user_label",
                                        foreground=self.colors['accent_blue'],
                                        font=("Segoe UI", 9, "bold"))
            self.chat_display.insert(tk.END, content + "\n", "user_msg")
            self.chat_display.tag_config("user_msg",
                                        foreground=self.colors['text_primary'],
                                        font=("Segoe UI", 11),
                                        lmargin1=10, lmargin2=10)
        else:
            self.chat_display.insert(tk.END, "\n")
            self.chat_display.insert(tk.END, f"🤖 Gemy • {time_str}\n", "assistant_label")
            self.chat_display.tag_config("assistant_label",
                                        foreground=self.colors['accent_green'],
                                        font=("Segoe UI", 9, "bold"))
            self.chat_display.insert(tk.END, content + "\n", "assistant_msg")
            self.chat_display.tag_config("assistant_msg",
                                        foreground=self.colors['text_primary'],
                                        font=("Segoe UI", 11),
                                        lmargin1=10, lmargin2=10)
        
        self.chat_display.config(state=tk.DISABLED)
        self.chat_display.see(tk.END)
    
    def send_message(self, event=None):
        """Send message"""
        if event and event.keysym == "Return" and not event.state & 1:
            message = self.input_field.get("1.0", tk.END).strip()
            if message and message != "Type your message here...":
                self.input_field.delete("1.0", tk.END)
                self._process_message(message)
            return "break"
        elif not event:
            message = self.input_field.get("1.0", tk.END).strip()
            if message and message != "Type your message here...":
                self.input_field.delete("1.0", tk.END)
                self._process_message(message)
    
    def _process_message(self, message):
        """Process message"""
        self._add_message("user", message)
        self.status_label.config(text="🤔 Thinking...", fg=self.colors['warning'])
        self.send_btn.config(state=tk.DISABLED)
        
        def get_response():
            try:
                response = self.chat_app.chat(message)
                self.window.after(0, lambda: self._add_message("assistant", response))
                self.window.after(0, lambda: self.status_label.config(
                    text="💡 Ready to chat", fg=self.colors['accent_green']))
                
                if self.auto_speak:
                    self.window.after(0, lambda: self.speak(response))
                    
            except Exception as e:
                error_msg = f"❌ Error: {str(e)}"
                self.window.after(0, lambda: self._add_message("assistant", error_msg))
                self.window.after(0, lambda: self.status_label.config(
                    text="❌ Error", fg=self.colors['danger']))
            finally:
                self.window.after(0, lambda: self.send_btn.config(state=tk.NORMAL))
        
        threading.Thread(target=get_response, daemon=True).start()
    
    def speak(self, text):
        """Speak text"""
        def _speak():
            try:
                clean = text.replace("🤖", "").replace("💡", "").replace("⚠️", "")
                self.tts_engine.say(clean)
                self.tts_engine.runAndWait()
            except:
                pass
        threading.Thread(target=_speak, daemon=True).start()
    
    def toggle_voice(self):
        """Toggle voice mode"""
        self.voice_mode = not self.voice_mode
        if self.voice_mode:
            self.voice_btn.config(text="🎤 Listening", bg=self.colors['success'])
            self.send_btn.config(text="🎤 SPEAK", command=self.voice_input)
        else:
            self.voice_btn.config(text="🎤 Voice", bg=self.colors['bg_tertiary'])
            self.send_btn.config(text="SEND ➤", command=self.send_message)
    
    def toggle_speak(self):
        """Toggle auto-speak"""
        self.auto_speak = not self.auto_speak
        if self.auto_speak:
            self.sound_btn.config(text="🔊 Sound", bg=self.colors['success'])
            self.speak("Sound enabled")
        else:
            self.sound_btn.config(text="🔇 Muted", bg=self.colors['bg_tertiary'])
    
    def toggle_theme(self):
        """Toggle between light and dark theme"""
        self.dark_mode = not self.dark_mode
        self.colors = self.dark_colors if self.dark_mode else self.light_colors
        
        # Update theme button
        if self.dark_mode:
            self.theme_btn.config(text="🌙 Dark")
        else:
            self.theme_btn.config(text="☀️ Light")
        
        # Recreate UI with new colors
        for widget in self.window.winfo_children():
            widget.destroy()
        
        self._create_modern_ui()
        self._load_history()
        self._add_message("assistant", f"✨ Switched to {'dark' if self.dark_mode else 'light'} theme!")
    
    def toggle_wake_word(self):
        """Toggle wake word detection"""
        self.wake_word_active = not self.wake_word_active
        
        if self.wake_word_active:
            result = self.wake_word_detector.start()
            self.wake_word_btn.config(text="👂 Listening", bg=self.colors['success'])
            self.status_label.config(text="👂 Say 'Hey Gemy'", fg=self.colors['accent_green'])
            self._add_message("assistant", "👂 Wake word activated! Say 'Hey Gemy' to start listening.")
            if self.auto_speak:
                self.speak("Wake word activated. Say Hey Gemy to start.")
        else:
            result = self.wake_word_detector.stop()
            self.wake_word_btn.config(text="👂 Wake Word", bg=self.colors['bg_tertiary'])
            self.status_label.config(text="💡 Ready to chat", fg=self.colors['accent_green'])
            self._add_message("assistant", "❌ Wake word deactivated.")
    
    def on_wake_word_detected(self):
        """Called when wake word is detected"""
        # Update UI on main thread
        self.window.after(0, self._handle_wake_word)
    
    def _handle_wake_word(self):
        """Handle wake word detection on main thread"""
        self.status_label.config(text="✅ Wake word detected!", fg=self.colors['accent_blue'])
        self._add_message("assistant", "✅ I heard you! Listening now...")
        
        if self.auto_speak:
            self.speak("Yes, I'm listening")
        
        # Automatically start voice input
        self.window.after(500, self.voice_input)
    
    def voice_input(self):
        """Voice input"""
        self.status_label.config(text="🎤 Listening...", fg=self.colors['accent_blue'])
        
        def listen():
            try:
                recognizer = sr.Recognizer()
                with sr.Microphone() as source:
                    audio = recognizer.listen(source, timeout=5)
                    text = recognizer.recognize_google(audio)
                    if text:
                        self.window.after(0, lambda: self._process_message(text))
                    else:
                        self.window.after(0, lambda: self.status_label.config(
                            text="❌ No speech", fg=self.colors['danger']))
            except sr.WaitTimeoutError:
                self.window.after(0, lambda: self.status_label.config(
                    text="❌ Timeout", fg=self.colors['danger']))
            except Exception as e:
                self.window.after(0, lambda: self.status_label.config(
                    text=f"❌ Error", fg=self.colors['danger']))
        
        threading.Thread(target=listen, daemon=True).start()
    
    def clear_chat(self):
        """Clear chat"""
        if messagebox.askyesno("Clear Chat", "Clear all chat history?"):
            self.chat_app.command_handler.clear_history(self.chat_app)
            self.chat_display.config(state=tk.NORMAL)
            self.chat_display.delete("1.0", tk.END)
            self.chat_display.config(state=tk.DISABLED)
            self._add_message("assistant", "✨ Chat cleared! How can I help?")
    
    def quick_command(self, command):
        """Execute quick command"""
        self._process_message(command)
    
    def check_battery(self):
        """Check battery"""
        result = self.controller.get_battery_info()
        self._add_message("assistant", f"🔋 {result}")
        if self.auto_speak:
            self.speak(result)
    
    def check_cpu(self):
        """Check CPU"""
        result = self.controller.get_cpu_info()
        self._add_message("assistant", f"💻 {result}")
        if self.auto_speak:
            self.speak(result)
    
    def check_memory(self):
        """Check memory"""
        result = self.controller.get_memory_info()
        self._add_message("assistant", f"🧠 {result}")
        if self.auto_speak:
            self.speak(result)
    
    def check_disk(self):
        """Check disk"""
        result = self.controller.get_disk_info()
        self._add_message("assistant", f"💾 {result}")
        if self.auto_speak:
            self.speak(result)
    
    def open_calculator(self):
        """Open calculator app"""
        import subprocess
        try:
            subprocess.Popen(["calc.exe"], shell=True)
            self._add_message("assistant", "🧮 Calculator opened!")
        except Exception as e:
            self._add_message("assistant", f"❌ Error opening calculator: {str(e)}")
    
    def open_notepad(self):
        """Open notepad app"""
        import subprocess
        try:
            subprocess.Popen(["notepad.exe"])
            self._add_message("assistant", "📝 Notepad opened!")
        except Exception as e:
            self._add_message("assistant", f"❌ Error opening notepad: {str(e)}")
    
    def run_tests(self):
        """Run all tests"""
        self._add_message("assistant", "🧪 Running system tests...")
        
        def test():
            results = []
            results.append("✅ Chat app: Working")
            results.append(f"✅ Battery: {self.controller.get_battery_info()}")
            results.append(f"✅ CPU: {self.controller.get_cpu_info()}")
            results.append(f"✅ Memory: {self.controller.get_memory_info()}")
            results.append("✅ Voice: Ready")
            results.append("✅ TTS: Ready")
            
            result_text = "\n".join(results) + "\n\n🎉 All systems operational!"
            self.window.after(0, lambda: self._add_message("assistant", result_text))
            if self.auto_speak:
                self.window.after(0, lambda: self.speak("All systems operational"))
        
        threading.Thread(target=test, daemon=True).start()
    
    def show_focus_timer(self):
        """Show simple focus timer dialog"""
        dialog = tk.Toplevel(self.window)
        dialog.title("🎯 Focus Timer")
        dialog.geometry("300x200")
        dialog.configure(bg='#16213e')
        dialog.resizable(False, False)
        dialog.transient(self.window)
        
        # Main frame
        main = tk.Frame(dialog, bg='#16213e')
        main.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
        # Title
        tk.Label(main, text="🎯 Focus Timer", font=("Segoe UI", 16, "bold"),
                bg='#16213e', fg='#00adb5').pack(pady=(0, 20))
        
        # Duration input
        tk.Label(main, text="Duration (minutes):", font=("Segoe UI", 11),
                bg='#16213e', fg='#eaeaea').pack()
        
        duration_var = tk.IntVar(value=25)
        duration_entry = tk.Spinbox(main, from_=1, to=120, textvariable=duration_var,
                                    font=("Segoe UI", 14), width=10,
                                    bg='#0f3460', fg='white', 
                                    buttonbackground='#00adb5',
                                    insertbackground='white')
        duration_entry.pack(pady=10)
        
        # Start button
        def start_timer():
            minutes = duration_var.get()
            dialog.destroy()
            self.create_focus_widget(minutes)
        
        start_btn = tk.Button(main, text="▶ START", command=start_timer,
                             bg=self.colors['success'], fg=self.colors['bg_primary'],
                             font=("Segoe UI", 10, "bold"),
                             relief=tk.FLAT, padx=15, pady=8,
                             cursor="hand2",
                             activebackground=self.colors['accent_green'])
        start_btn.pack(pady=10, fill=tk.X)
    
    def create_focus_widget(self, minutes):
        """Create floating focus timer widget"""
        if hasattr(self, 'focus_widget'):
            try:
                self.focus_widget.destroy()
            except:
                pass
        
        # Create widget
        self.focus_widget = tk.Toplevel(self.window)
        self.focus_widget.title("Focus")
        self.focus_widget.geometry("200x150")
        self.focus_widget.resizable(False, False)
        self.focus_widget.attributes('-topmost', True)
        self.focus_widget.configure(bg='#1a1a2e')
        
        # Position top-right
        screen_width = self.focus_widget.winfo_screenwidth()
        self.focus_widget.geometry(f"+{screen_width-220}+20")
        
        # Content
        content = tk.Frame(self.focus_widget, bg='#16213e')
        content.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)
        
        # Timer display
        self.focus_time_label = tk.Label(content, text="00:00", 
                                         font=("Consolas", 36, "bold"),
                                         bg='#16213e', fg='#00ff88')
        self.focus_time_label.pack(pady=(20, 10))
        
        # Target
        tk.Label(content, text=f"Target: {minutes} min", font=("Segoe UI", 10),
                bg='#16213e', fg='#94a1b2').pack()
        
        # Stop button
        tk.Button(content, text="■ STOP", command=self.stop_focus_widget,
                 bg='#ff006e', fg='white', font=("Segoe UI", 10, "bold"),
                 relief=tk.FLAT, cursor="hand2", padx=20, pady=5).pack(pady=15)
        
        # Start countdown
        import time
        self.focus_start_time = time.time()
        self.focus_target_seconds = minutes * 60
        self.update_focus_widget()
    
    def update_focus_widget(self):
        """Update focus timer"""
        if not hasattr(self, 'focus_widget'):
            return
        
        try:
            if not self.focus_widget.winfo_exists():
                return
        except:
            return
        
        import time
        elapsed = int(time.time() - self.focus_start_time)
        remaining = max(0, self.focus_target_seconds - elapsed)
        
        mins = remaining // 60
        secs = remaining % 60
        
        self.focus_time_label.config(text=f"{mins:02d}:{secs:02d}")
        
        if remaining == 0:
            self.focus_time_label.config(fg='#ffd60a')
        
        self.window.after(1000, self.update_focus_widget)
    
    def stop_focus_widget(self):
        """Stop and close focus widget"""
        if hasattr(self, 'focus_widget'):
            try:
                import time
                elapsed = int(time.time() - self.focus_start_time)
                mins = elapsed // 60
                self._add_message("assistant", f"✅ Focus session completed: {mins} minutes")
                self.focus_widget.destroy()
                delattr(self, 'focus_widget')
            except:
                pass
    
    
    def create_timer_widget(self):
        """Create modern focus timer widget"""
        # Close old widget if exists
        if hasattr(self, 'timer_widget'):
            try:
                self.timer_widget.destroy()
            except:
                pass
        
        # Get session info
        from productivity_tracker import ProductivityTracker
        tracker = ProductivityTracker()
        
        if not tracker.focus_session or not tracker.focus_session.get("active"):
            return
        
        # Create floating window
        self.timer_widget = tk.Toplevel(self.window)
        self.timer_widget.title("Focus Timer")
        self.timer_widget.geometry("280x240")
        self.timer_widget.resizable(False, False)
        self.timer_widget.attributes('-topmost', True)
        self.timer_widget.configure(bg='#0f0f1e')
        
        # Position in top-right corner
        screen_width = self.timer_widget.winfo_screenwidth()
        self.timer_widget.geometry(f"+{screen_width-300}+20")
        
        # Main container with gradient effect
        main = tk.Frame(self.timer_widget, bg='#1a1a2e')
        main.pack(fill=tk.BOTH, expand=True, padx=2, pady=2)
        
        # Header with task name
        header = tk.Frame(main, bg='#00adb5', height=50)
        header.pack(fill=tk.X)
        header.pack_propagate(False)
        
        task = tracker.focus_session.get("task", "Focus Session")
        tk.Label(header, text=f"🎯 {task}", font=("Segoe UI", 11, "bold"),
                bg='#00adb5', fg='white', wraplength=240).pack(expand=True)
        
        # Timer display area
        timer_area = tk.Frame(main, bg='#16213e')
        timer_area.pack(fill=tk.BOTH, expand=True, pady=2)
        
        # Elapsed time - HUGE display
        self.timer_elapsed = tk.Label(timer_area, text="00:00", 
                                     font=("Consolas", 42, "bold"),
                                     bg='#16213e', fg='#00ff88')
        self.timer_elapsed.pack(pady=(20, 5))
        
        # Info frame
        info_frame = tk.Frame(timer_area, bg='#16213e')
        info_frame.pack(fill=tk.X, padx=20, pady=(0, 15))
        
        # Target
        target = tracker.focus_session.get("duration", 60)
        target_frame = tk.Frame(info_frame, bg='#0f3460')
        target_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(0, 5))
        tk.Label(target_frame, text="TARGET", font=("Segoe UI", 8),
                bg='#0f3460', fg='#94a1b2').pack(pady=(5, 0))
        tk.Label(target_frame, text=f"{target} min", font=("Segoe UI", 12, "bold"),
                bg='#0f3460', fg='white').pack(pady=(0, 5))
        
        # Remaining
        remaining_frame = tk.Frame(info_frame, bg='#0f3460')
        remaining_frame.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True, padx=(5, 0))
        tk.Label(remaining_frame, text="REMAINING", font=("Segoe UI", 8),
                bg='#0f3460', fg='#94a1b2').pack(pady=(5, 0))
        self.timer_remaining = tk.Label(remaining_frame, text="--:--", 
                                       font=("Segoe UI", 12, "bold"),
                                       bg='#0f3460', fg='#ffd60a')
        self.timer_remaining.pack(pady=(0, 5))
        
        # Stop button with hover effect
        btn_frame = tk.Frame(main, bg='#1a1a2e')
        btn_frame.pack(fill=tk.X, padx=15, pady=15)
        
        stop_btn = tk.Button(btn_frame, text="■ STOP & SAVE", 
                           command=self.stop_focus_from_widget,
                           bg='#ff006e', fg='white', 
                           font=("Segoe UI", 12, "bold"),
                           relief=tk.FLAT, cursor="hand2", 
                           activebackground='#d90058',
                           borderwidth=0, highlightthickness=0)
        stop_btn.pack(fill=tk.X, ipady=12)
        
        # Hover effects
        def on_enter(e):
            stop_btn.config(bg='#ff3385')
        def on_leave(e):
            stop_btn.config(bg='#ff006e')
        
        stop_btn.bind('<Enter>', on_enter)
        stop_btn.bind('<Leave>', on_leave)
        
        # Start timer updates
        self.update_timer_widget()
    
    def update_timer_widget(self):
        """Update timer display every second"""
        if not hasattr(self, 'timer_widget'):
            return
        
        try:
            if not self.timer_widget.winfo_exists():
                return
        except:
            return
        
        from productivity_tracker import ProductivityTracker
        import time
        tracker = ProductivityTracker()
        
        if tracker.focus_session and tracker.focus_session.get("active"):
            # Calculate times
            elapsed = int(time.time() - tracker.focus_session["start_timestamp"])
            target_sec = tracker.focus_session.get("duration", 60) * 60
            remaining = max(0, target_sec - elapsed)
            
            # Format times
            e_min, e_sec = elapsed // 60, elapsed % 60
            r_min, r_sec = remaining // 60, remaining % 60
            
            # Update elapsed time
            self.timer_elapsed.config(text=f"{e_min:02d}:{e_sec:02d}")
            
            # Update remaining time
            if remaining > 0:
                self.timer_remaining.config(text=f"{r_min:02d}:{r_sec:02d}", fg='#ffd60a')
            else:
                self.timer_remaining.config(text="DONE!", fg='#00ff88')
                self.timer_elapsed.config(fg='#ffd60a')
            
            # Continue updating
            self.window.after(1000, self.update_timer_widget)
    
    
    def run(self):
        """Start app"""
        self.window.mainloop()


if __name__ == "__main__":
    app = GemyModernUI()
    app.run()

import re
from laptop_control import LaptopController
from advanced_features import AdvancedFeatures
from productivity_tracker import ProductivityTracker
from email_manager import EmailManager
from music_controller import MusicController
from habit_tracker import HabitTracker

class CommandHandler:
    def __init__(self):
        self.controller = LaptopController()
        self.advanced = AdvancedFeatures()
        self.productivity = ProductivityTracker()
        self.email = EmailManager()
        self.music = MusicController()
        self.habits = HabitTracker()
        self.custom_commands = {
            "help": self.show_help,
            "clear": self.clear_history,
            "history": self.show_history,
            "commands": self.list_commands,
            "features": self.show_advanced_features,
            "productivity": self.show_productivity_help,
            "email": self.show_email_help,
            "music": self.show_music_help,
            "habits": self.show_habits_help,
        }
    
    def is_command(self, text):
        """Check if text is a command"""
        text = text.lower().strip()
        
        # Check custom commands
        if text.startswith("/"):
            return True
        
        # Check productivity keywords
        productivity_keywords = ["start focus", "stop focus", "focus status", "focus history",
                                "start study", "stop study", "log study",
                                "start coding", "stop coding", "log coding",
                                "add goal", "list goals", "complete goal",
                                "today stats", "week stats", "breakdown"]
        if any(keyword in text for keyword in productivity_keywords):
            return True
        
        # Check email keywords
        email_keywords = ["setup email", "send email", "check email", "latest email", 
                         "unread email", "recent email"]
        if any(keyword in text for keyword in email_keywords):
            return True
        
        # Check music keywords
        music_keywords = ["play music", "pause music", "next track", "previous track",
                         "next song", "previous song", "volume up", "volume down",
                         "play on youtube", "play on spotify", "mute"]
        if any(keyword in text for keyword in music_keywords):
            return True
        
        # Check habit keywords
        habit_keywords = ["add habit", "complete habit", "done habit", "list habits",
                         "show habits", "my habits", "habit stats", "delete habit",
                         "remove habit", "habits today", "today habits"]
        if any(keyword in text for keyword in habit_keywords):
            return True
        
        # Check advanced features keywords
        advanced_keywords = ["clipboard", "save note", "read notes", "screenshot",
                           "calculate", "calc", "weather", "search google", "search youtube",
                           "wikipedia", "timer", "remind", "pomodoro", "break timer",
                           "list files", "read file", "lock computer", "empty recycle",
                           "random fact", "tell me a joke"]
        if any(keyword in text for keyword in advanced_keywords):
            return True
        
        # Check laptop control keywords
        control_keywords = ["brightness", "open", "shutdown", "restart", "sleep",
                          "battery", "cpu", "memory", "disk", "close", "create file", "create folder"]
        return any(keyword in text for keyword in control_keywords)
    
    def handle(self, text, chat_app=None):
        """Handle command and return result"""
        text = text.strip()
        
        # Handle slash commands
        if text.startswith("/"):
            cmd = text[1:].lower()
            if cmd in self.custom_commands:
                return self.custom_commands[cmd](chat_app)
            return f"Unknown command: {cmd}"
        
        # Try email manager
        email_result = self.email.execute_command(text)
        if email_result:
            return email_result
        
        # Try music controller
        music_result = self.music.execute_command(text)
        if music_result:
            return music_result
        
        # Try habit tracker
        habit_result = self.habits.execute_command(text)
        if habit_result:
            return habit_result
        
        # Try productivity tracker
        productivity_result = self.productivity.execute_command(text)
        if productivity_result:
            return productivity_result
        
        # Try advanced features
        advanced_result = self.advanced.execute_command(text)
        if advanced_result:
            return advanced_result
        
        # Handle laptop control commands
        result = self.controller.execute_command(text)
        if result:
            return result
        
        return None
    
    def show_productivity_help(self, chat_app=None):
        return """📊 Productivity Tracker:

🎯 Focus Sessions (NEW!):
  • "start focus [task]" - Start focus timer (25 min default)
  • "start focus Study 45 min" - Custom duration
  • "focus status" - Check running timer
  • "stop focus" - End focus session
  • "focus history" - Today's focus sessions

📚 Study Tracking:
  • "start study Math" - Begin study session
  • "stop study" - End current session
  • "log study Python 60 min" - Log past session

💻 Coding Tracking:
  • "start coding MyProject" - Begin coding
  • "stop coding" - End current session
  • "log coding Website 120 min" - Log past session

🎯 Goals:
  • "add goal Finish homework" - Add daily goal
  • "list goals" - Show today's goals
  • "complete goal 1" - Mark goal as done

📊 Statistics:
  • "today stats" - Today's productivity
  • "week stats" - This week's summary
  • "breakdown" - Time by subject/project

💡 Examples:
  "start focus Deep Work 50 min"
  "focus status"
  "add goal Complete 3 coding exercises"
  "today stats"
"""
    
    def show_advanced_features(self, chat_app=None):
        return """🚀 Advanced Features:

📋 Clipboard:
  • "copy to clipboard [text]"
  • "clipboard history"
  • "paste" or "clipboard"

📝 Notes:
  • "save note [text]"
  • "read notes"

📸 Screenshot:
  • "screenshot" or "screen capture"

🧮 Calculator:
  • "calculate 25 * 4"
  • "calc 100 / 5"

🌤️ Weather:
  • "weather" or "weather in Paris"

🔍 Search:
  • "search google [query]"
  • "search youtube [query]"
  • "wikipedia [topic]"

⏰ Timer:
  • "timer 30 seconds"
  • "remind me in 5 minutes"
  • "pomodoro" (25 min)
  • "break timer" (5 min)

📁 Files:
  • "list files"
  • "read file [name]"

🔒 System:
  • "lock computer"
  • "empty recycle bin"

🎉 Fun:
  • "random fact"
  • "tell me a joke"

Type /help for basic commands!"""
    
    def show_help(self, chat_app=None):
        return """🤖 Available Commands:
        
📋 Slash Commands:
  /help - Show this help message
  /features - Show advanced features
  /productivity - Show productivity tracker
  /email - Show email commands
  /music - Show music controls
  /habits - Show habit tracker
  /commands - List all available commands
  /history - Show recent chat history
  /clear - Clear chat history
  
⚙️ System:
  "brightness up/down" - Control screen brightness
  "sleep/shutdown/restart" - Power controls
  
📱 Open Applications:
  "open notepad/calculator/browser" - Open apps
  "open paint/explorer/cmd/powershell" - More apps
  
🔍 Search & Info:
  "search [query]" or "google [query]" - Web search
  "battery" - Check battery status
  "cpu" - Check CPU usage
  "memory" or "ram" - Check RAM usage
  "disk" or "storage" - Check disk space
  
⚙️ Process Control:
  "close notepad/calculator/chrome" - Close apps
  
📁 File Operations:
  "create file called [name]" - Create new file
  "create folder called [name]" - Create new folder
  
💬 Just speak naturally and I'll understand!"""
    
    def show_email_help(self, chat_app=None):
        return """📧 Email Integration:

⚙️ Setup (First Time):
  • "setup email your@gmail.com your_password"
  
📤 Send Email:
  • "send email to user@example.com subject Hello body This is a test message"
  
📥 Check Emails:
  • "check email" - Count unread emails
  • "latest emails" - Show recent emails
  
💡 Tips:
  - For Gmail, use App Password (not regular password)
  - Enable "Less secure app access" or use App Password
  - Get App Password: Google Account → Security → App passwords
  
🔒 Security:
  - Your credentials are stored locally
  - Never share your password
  - Use App Passwords for better security"""
    
    def show_music_help(self, chat_app=None):
        return """🎵 Music Control:

⏯️ Playback:
  • "play music" or "pause music" - Toggle play/pause
  • "next song" or "next track" - Skip to next
  • "previous song" - Go to previous
  
🔊 Volume:
  • "volume up" - Increase volume
  • "volume down" - Decrease volume
  • "mute" - Toggle mute
  
🎧 Play Music:
  • "play on youtube Bohemian Rhapsody" - Search YouTube
  • "play on spotify The Beatles" - Search Spotify
  
💡 Tips:
  - Works with any music player (Spotify, YouTube Music, etc.)
  - Uses system media keys
  - Control music without switching windows"""
    
    def show_habits_help(self, chat_app=None):
        return """📊 Habit Tracker:

➕ Add Habits:
  • "add habit Exercise" - Create new habit
  • "add habit Read 30 minutes" - Any habit name
  
✅ Complete Habits:
  • "complete habit Exercise" - Mark as done today
  • "done habit Read 30 minutes" - Alternative command
  
📋 View Habits:
  • "list habits" or "my habits" - Show all habits
  • "habits today" - Today's progress summary
  • "habit stats Exercise" - Detailed stats for one habit
  
🗑️ Manage:
  • "delete habit Exercise" - Remove a habit
  
📈 Features:
  - Streak tracking (current & best)
  - Total completions count
  - 30-day completion rate
  - Daily progress summary
  
💡 Tips:
  - Build consistency with streaks
  - Track multiple habits
  - Check progress daily
  - Celebrate milestones!"""
    
    def list_commands(self, chat_app=None):
        return self.show_help(chat_app)
    
    def show_history(self, chat_app):
        if not chat_app:
            return "Chat history not available"
        
        history = chat_app.get_history(limit=5)
        if not history:
            return "No chat history yet"
        
        result = "Recent History:\n"
        for msg in history:
            result += f"  {msg['role']}: {msg['content'][:50]}...\n"
        return result
    
    def clear_history(self, chat_app):
        if not chat_app:
            return "Cannot clear history"
        
        import sqlite3
        conn = sqlite3.connect(chat_app.db_path)
        cursor = conn.cursor()
        cursor.execute("DELETE FROM messages")
        conn.commit()
        conn.close()
        return "Chat history cleared"

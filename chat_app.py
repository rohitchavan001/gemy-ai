import sqlite3
import os
from datetime import datetime
from groq import Groq
from command_handler import CommandHandler

class ChatApp:
    def __init__(self, db_path=None):
        # Groq API key - embedded for standalone EXE
        api_key = os.getenv("GROQ_API_KEY") or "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"
        self.client = Groq(api_key=api_key)
        
        # Use AppData folder for database (works with EXE)
        if db_path is None:
            app_data = os.path.join(os.path.expanduser("~"), "AppData", "Local", "Gemy")
            os.makedirs(app_data, exist_ok=True)
            db_path = os.path.join(app_data, "chat_history.db")
        
        self.db_path = db_path
        self.command_handler = CommandHandler()
        self._init_db()
    
    def _init_db(self):
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS messages (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                role TEXT NOT NULL,
                content TEXT NOT NULL,
                timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
            )
        """)
        conn.commit()
        conn.close()
    
    def save_message(self, role, content):
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        cursor.execute("INSERT INTO messages (role, content) VALUES (?, ?)", (role, content))
        conn.commit()
        conn.close()
    
    def get_history(self, limit=10):
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        cursor.execute("SELECT role, content FROM messages ORDER BY id DESC LIMIT ?", (limit,))
        messages = [{"role": row[0], "content": row[1]} for row in cursor.fetchall()]
        conn.close()
        return list(reversed(messages))
    
    def chat(self, user_message):
        # Check if it's a command
        if self.command_handler.is_command(user_message):
            result = self.command_handler.handle(user_message, self)
            if result:
                return result
        
        self.save_message("user", user_message)
        history = self.get_history()
        
        # System prompt - helpful assistant that can generate code
        system_message = {
            "role": "system",
            "content": "You are a helpful AI assistant. Be friendly, natural, and thorough. When generating code, provide complete, working examples with explanations. For long code, break it into logical sections if needed."
        }
        
        messages = [system_message] + history
        
        try:
            response = self.client.chat.completions.create(
                model="llama-3.3-70b-versatile",  # Free Groq model
                messages=messages,
                temperature=0.7,
                max_tokens=8000  # Increased for code generation
            )
            
            assistant_message = response.choices[0].message.content
            self.save_message("assistant", assistant_message)
            return assistant_message
        except Exception as e:
            return f"Error: {str(e)}\n\nGet free API key from: https://console.groq.com/keys\nSet it: set GROQ_API_KEY=your-key"

if __name__ == "__main__":
    app = ChatApp()
    print("Chat App (type 'quit' to exit)")
    
    while True:
        user_input = input("\nYou: ")
        if user_input.lower() == "quit":
            break
        
        response = app.chat(user_input)
        print(f"Assistant: {response}")

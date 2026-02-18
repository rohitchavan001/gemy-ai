import json
import os
from datetime import datetime, timedelta

class HabitTracker:
    def __init__(self):
        # Use AppData folder for data files
        app_data = os.path.join(os.path.expanduser("~"), "AppData", "Local", "Gemy")
        os.makedirs(app_data, exist_ok=True)
        self.data_file = os.path.join(app_data, "habits_data.json")
        
        self.habits = self.load_habits()
    
    def load_habits(self):
        """Load habits from file"""
        if os.path.exists(self.data_file):
            with open(self.data_file, 'r') as f:
                return json.load(f)
        return {"habits": {}, "completions": {}}
    
    def save_habits(self):
        """Save habits to file"""
        with open(self.data_file, 'w') as f:
            json.dump(self.habits, f, indent=2)
    
    def add_habit(self, habit_name):
        """Add a new habit"""
        if habit_name in self.habits["habits"]:
            return f"❌ Habit '{habit_name}' already exists"
        
        self.habits["habits"][habit_name] = {
            "created": datetime.now().strftime("%Y-%m-%d"),
            "streak": 0,
            "best_streak": 0,
            "total_completions": 0
        }
        self.save_habits()
        return f"✅ Added habit: {habit_name}"
    
    def complete_habit(self, habit_name):
        """Mark habit as complete for today"""
        if habit_name not in self.habits["habits"]:
            return f"❌ Habit '{habit_name}' not found. Add it first!"
        
        today = datetime.now().strftime("%Y-%m-%d")
        
        # Initialize completions dict if needed
        if habit_name not in self.habits["completions"]:
            self.habits["completions"][habit_name] = []
        
        # Check if already completed today
        if today in self.habits["completions"][habit_name]:
            return f"✅ '{habit_name}' already completed today!"
        
        # Add completion
        self.habits["completions"][habit_name].append(today)
        
        # Update streak
        self.update_streak(habit_name)
        
        # Update total completions
        self.habits["habits"][habit_name]["total_completions"] += 1
        
        self.save_habits()
        
        streak = self.habits["habits"][habit_name]["streak"]
        return f"🎉 '{habit_name}' completed! Current streak: {streak} day(s)"
    
    def update_streak(self, habit_name):
        """Update streak for a habit"""
        completions = self.habits["completions"].get(habit_name, [])
        if not completions:
            self.habits["habits"][habit_name]["streak"] = 0
            return
        
        # Sort completions
        completions.sort(reverse=True)
        
        # Calculate current streak
        streak = 0
        today = datetime.now().date()
        
        for i, completion_str in enumerate(completions):
            completion_date = datetime.strptime(completion_str, "%Y-%m-%d").date()
            expected_date = today - timedelta(days=i)
            
            if completion_date == expected_date:
                streak += 1
            else:
                break
        
        self.habits["habits"][habit_name]["streak"] = streak
        
        # Update best streak
        if streak > self.habits["habits"][habit_name]["best_streak"]:
            self.habits["habits"][habit_name]["best_streak"] = streak
    
    def list_habits(self):
        """List all habits with stats"""
        if not self.habits["habits"]:
            return "📋 No habits tracked yet. Add one with: 'add habit Exercise'"
        
        result = "📋 Your Habits:\n\n"
        today = datetime.now().strftime("%Y-%m-%d")
        
        for habit_name, data in self.habits["habits"].items():
            # Check if completed today
            completed_today = today in self.habits["completions"].get(habit_name, [])
            status = "✅" if completed_today else "⭕"
            
            result += f"{status} {habit_name}\n"
            result += f"   Streak: {data['streak']} days (Best: {data['best_streak']})\n"
            result += f"   Total: {data['total_completions']} times\n\n"
        
        return result
    
    def get_habit_stats(self, habit_name):
        """Get detailed stats for a habit"""
        if habit_name not in self.habits["habits"]:
            return f"❌ Habit '{habit_name}' not found"
        
        data = self.habits["habits"][habit_name]
        completions = self.habits["completions"].get(habit_name, [])
        
        result = f"📊 Stats for '{habit_name}':\n\n"
        result += f"Current Streak: {data['streak']} days\n"
        result += f"Best Streak: {data['best_streak']} days\n"
        result += f"Total Completions: {data['total_completions']}\n"
        result += f"Created: {data['created']}\n"
        
        # Calculate completion rate (last 30 days)
        if completions:
            last_30_days = [(datetime.now() - timedelta(days=i)).strftime("%Y-%m-%d") 
                           for i in range(30)]
            completed_in_30 = sum(1 for date in completions if date in last_30_days)
            rate = (completed_in_30 / 30) * 100
            result += f"30-Day Rate: {rate:.1f}%\n"
        
        return result
    
    def delete_habit(self, habit_name):
        """Delete a habit"""
        if habit_name not in self.habits["habits"]:
            return f"❌ Habit '{habit_name}' not found"
        
        del self.habits["habits"][habit_name]
        if habit_name in self.habits["completions"]:
            del self.habits["completions"][habit_name]
        
        self.save_habits()
        return f"🗑️ Deleted habit: {habit_name}"
    
    def get_today_summary(self):
        """Get summary of today's habits"""
        if not self.habits["habits"]:
            return "📋 No habits tracked yet"
        
        today = datetime.now().strftime("%Y-%m-%d")
        total = len(self.habits["habits"])
        completed = 0
        
        for habit_name in self.habits["habits"]:
            if today in self.habits["completions"].get(habit_name, []):
                completed += 1
        
        result = f"📊 Today's Progress: {completed}/{total} habits completed\n\n"
        
        if completed == total:
            result += "🎉 All habits completed! Great job!"
        elif completed > 0:
            result += "💪 Keep going! You're doing great!"
        else:
            result += "⏰ Time to start your habits!"
        
        return result
    
    def execute_command(self, command):
        """Execute habit tracking commands"""
        cmd = command.lower()
        
        # Add habit
        if "add habit" in cmd:
            habit_name = command.split("add habit", 1)[1].strip()
            if habit_name:
                return self.add_habit(habit_name)
            return "Usage: 'add habit Exercise'"
        
        # Complete habit
        elif "complete habit" in cmd or "done habit" in cmd:
            habit_name = command.replace("complete habit", "").replace("done habit", "").strip()
            if habit_name:
                return self.complete_habit(habit_name)
            return "Usage: 'complete habit Exercise'"
        
        # List habits
        elif "list habits" in cmd or "show habits" in cmd or "my habits" in cmd:
            return self.list_habits()
        
        # Habit stats
        elif "habit stats" in cmd:
            habit_name = command.split("habit stats", 1)[1].strip()
            if habit_name:
                return self.get_habit_stats(habit_name)
            return "Usage: 'habit stats Exercise'"
        
        # Delete habit
        elif "delete habit" in cmd or "remove habit" in cmd:
            habit_name = command.replace("delete habit", "").replace("remove habit", "").strip()
            if habit_name:
                return self.delete_habit(habit_name)
            return "Usage: 'delete habit Exercise'"
        
        # Today summary
        elif "habits today" in cmd or "today habits" in cmd:
            return self.get_today_summary()
        
        return None

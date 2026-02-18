"""
Productivity Tracker for Gemy AI Assistant
Track study hours, coding time, daily goals, and focus sessions
"""

import json
import os
import time
import threading
from datetime import datetime, timedelta

class ProductivityTracker:
    def __init__(self, data_file=None):
        # Use AppData folder for data files
        if data_file is None:
            app_data = os.path.join(os.path.expanduser("~"), "AppData", "Local", "Gemy")
            os.makedirs(app_data, exist_ok=True)
            data_file = os.path.join(app_data, "productivity_data.json")
        
        self.data_file = data_file
        self.data = self.load_data()
        self.focus_session = None
        self.focus_timer_thread = None
    
    def load_data(self):
        """Load productivity data from file"""
        if os.path.exists(self.data_file):
            try:
                with open(self.data_file, 'r') as f:
                    data = json.load(f)
                    # Ensure focus_sessions key exists
                    if "focus_sessions" not in data:
                        data["focus_sessions"] = []
                    return data
            except:
                return self.init_data()
        return self.init_data()
    
    def init_data(self):
        """Initialize empty data structure"""
        return {
            "study_sessions": [],
            "coding_sessions": [],
            "goals": [],
            "focus_sessions": [],
            "daily_stats": {}
        }
    
    def save_data(self):
        """Save data to file"""
        try:
            with open(self.data_file, 'w') as f:
                json.dump(self.data, f, indent=2)
            return True
        except:
            return False
    
    # ============ STUDY TRACKING ============
    def start_study(self, subject="General"):
        """Start a study session"""
        session = {
            "subject": subject,
            "start_time": datetime.now().isoformat(),
            "end_time": None,
            "duration": 0,
            "date": datetime.now().strftime("%Y-%m-%d")
        }
        self.data["study_sessions"].append(session)
        self.save_data()
        return f"📚 Study session started: {subject}"
    
    def stop_study(self):
        """Stop current study session"""
        for session in reversed(self.data["study_sessions"]):
            if session["end_time"] is None:
                session["end_time"] = datetime.now().isoformat()
                start = datetime.fromisoformat(session["start_time"])
                end = datetime.fromisoformat(session["end_time"])
                duration = (end - start).total_seconds() / 60  # minutes
                session["duration"] = round(duration, 2)
                self.save_data()
                return f"✅ Study session ended: {duration:.0f} minutes ({session['subject']})"
        return "❌ No active study session"
    
    def log_study(self, subject, minutes):
        """Log completed study session"""
        session = {
            "subject": subject,
            "start_time": (datetime.now() - timedelta(minutes=minutes)).isoformat(),
            "end_time": datetime.now().isoformat(),
            "duration": minutes,
            "date": datetime.now().strftime("%Y-%m-%d")
        }
        self.data["study_sessions"].append(session)
        self.save_data()
        return f"✅ Logged {minutes} minutes of {subject} study"
    
    # ============ CODING TRACKING ============
    def start_coding(self, project="General"):
        """Start a coding session"""
        session = {
            "project": project,
            "start_time": datetime.now().isoformat(),
            "end_time": None,
            "duration": 0,
            "date": datetime.now().strftime("%Y-%m-%d")
        }
        self.data["coding_sessions"].append(session)
        self.save_data()
        return f"💻 Coding session started: {project}"
    
    def stop_coding(self):
        """Stop current coding session"""
        for session in reversed(self.data["coding_sessions"]):
            if session["end_time"] is None:
                session["end_time"] = datetime.now().isoformat()
                start = datetime.fromisoformat(session["start_time"])
                end = datetime.fromisoformat(session["end_time"])
                duration = (end - start).total_seconds() / 60  # minutes
                session["duration"] = round(duration, 2)
                self.save_data()
                return f"✅ Coding session ended: {duration:.0f} minutes ({session['project']})"
        return "❌ No active coding session"
    
    def log_coding(self, project, minutes):
        """Log completed coding session"""
        session = {
            "project": project,
            "start_time": (datetime.now() - timedelta(minutes=minutes)).isoformat(),
            "end_time": datetime.now().isoformat(),
            "duration": minutes,
            "date": datetime.now().strftime("%Y-%m-%d")
        }
        self.data["coding_sessions"].append(session)
        self.save_data()
        return f"✅ Logged {minutes} minutes of {project} coding"
    
    # ============ GOALS ============
    def add_goal(self, goal_text):
        """Add a daily goal"""
        goal = {
            "text": goal_text,
            "created": datetime.now().isoformat(),
            "completed": False,
            "date": datetime.now().strftime("%Y-%m-%d")
        }
        self.data["goals"].append(goal)
        self.save_data()
        return f"🎯 Goal added: {goal_text}"
    
    def complete_goal(self, goal_index):
        """Mark goal as completed"""
        today = datetime.now().strftime("%Y-%m-%d")
        today_goals = [g for g in self.data["goals"] if g["date"] == today and not g["completed"]]
        
        if 0 <= goal_index < len(today_goals):
            for goal in self.data["goals"]:
                if goal == today_goals[goal_index]:
                    goal["completed"] = True
                    self.save_data()
                    return f"✅ Goal completed: {goal['text']}"
        return "❌ Goal not found"
    
    def list_goals(self):
        """List today's goals"""
        today = datetime.now().strftime("%Y-%m-%d")
        today_goals = [g for g in self.data["goals"] if g["date"] == today]
        
        if not today_goals:
            return "📋 No goals for today. Add one with 'add goal [text]'"
        
        result = "🎯 Today's Goals:\n"
        for i, goal in enumerate(today_goals):
            status = "✅" if goal["completed"] else "⬜"
            result += f"{i+1}. {status} {goal['text']}\n"
        return result
    
    # ============ FOCUS SESSIONS ============
    def start_focus(self, task="Work", duration=25):
        """Start a focus session with timer"""
        if self.focus_session and self.focus_session.get("active"):
            elapsed = int(time.time() - self.focus_session["start_timestamp"])
            return f"⚠️ Focus session already running: {task} ({elapsed//60}:{elapsed%60:02d} elapsed)"
        
        self.focus_session = {
            "task": task,
            "duration": duration,
            "start_time": datetime.now().isoformat(),
            "start_timestamp": time.time(),
            "date": datetime.now().strftime("%Y-%m-%d"),
            "active": True
        }
        
        return f"🎯 Focus session started: {task} ({duration} minutes)\nStay focused! Timer running..."
    
    def stop_focus(self):
        """Stop current focus session"""
        if not self.focus_session or not self.focus_session.get("active"):
            return "❌ No active focus session"
        
        elapsed = int(time.time() - self.focus_session["start_timestamp"])
        self.focus_session["end_time"] = datetime.now().isoformat()
        self.focus_session["actual_duration"] = round(elapsed / 60, 2)
        self.focus_session["active"] = False
        
        # Save to history
        self.data["focus_sessions"].append(self.focus_session.copy())
        self.save_data()
        
        task = self.focus_session["task"]
        minutes = elapsed // 60
        seconds = elapsed % 60
        
        self.focus_session = None
        return f"✅ Focus session completed: {task}\nTime: {minutes}:{seconds:02d}"
    
    def focus_status(self):
        """Get current focus session status"""
        if not self.focus_session or not self.focus_session.get("active"):
            return "⏸️ No active focus session\n\nStart one with: 'start focus [task]'"
        
        elapsed = int(time.time() - self.focus_session["start_timestamp"])
        target = self.focus_session["duration"] * 60
        remaining = max(0, target - elapsed)
        
        elapsed_min = elapsed // 60
        elapsed_sec = elapsed % 60
        remaining_min = remaining // 60
        remaining_sec = remaining % 60
        
        progress = min(100, int((elapsed / target) * 100))
        bar_length = 20
        filled = int((progress / 100) * bar_length)
        bar = "█" * filled + "░" * (bar_length - filled)
        
        status = f"""🎯 Focus Session Active

Task: {self.focus_session['task']}
Target: {self.focus_session['duration']} minutes

⏱️ Elapsed: {elapsed_min}:{elapsed_sec:02d}
⏳ Remaining: {remaining_min}:{remaining_sec:02d}

Progress: [{bar}] {progress}%

Keep going! 💪"""
        
        return status
    
    def get_focus_history(self):
        """Get today's focus sessions"""
        today = datetime.now().strftime("%Y-%m-%d")
        today_sessions = [s for s in self.data["focus_sessions"] if s["date"] == today]
        
        if not today_sessions:
            return "📊 No focus sessions today yet"
        
        total_time = sum(s.get("actual_duration", 0) for s in today_sessions)
        
        result = f"📊 Today's Focus Sessions ({len(today_sessions)} sessions, {total_time:.0f} min total):\n\n"
        for i, session in enumerate(today_sessions, 1):
            duration = session.get("actual_duration", 0)
            result += f"{i}. {session['task']} - {duration:.0f} min\n"
        
        return result
    
    # ============ STATISTICS ============
    def get_today_stats(self):
        """Get today's productivity stats"""
        today = datetime.now().strftime("%Y-%m-%d")
        
        study_time = sum(s["duration"] for s in self.data["study_sessions"] if s["date"] == today)
        coding_time = sum(s["duration"] for s in self.data["coding_sessions"] if s["date"] == today)
        focus_time = sum(s.get("actual_duration", 0) for s in self.data["focus_sessions"] if s["date"] == today)
        
        today_goals = [g for g in self.data["goals"] if g["date"] == today]
        completed_goals = sum(1 for g in today_goals if g["completed"])
        total_goals = len(today_goals)
        
        result = f"""📊 Today's Productivity ({today}):

📚 Study Time: {study_time:.0f} minutes ({study_time/60:.1f} hours)
💻 Coding Time: {coding_time:.0f} minutes ({coding_time/60:.1f} hours)
🎯 Focus Time: {focus_time:.0f} minutes ({focus_time/60:.1f} hours)
⏱️  Total Time: {(study_time + coding_time + focus_time):.0f} minutes ({(study_time + coding_time + focus_time)/60:.1f} hours)

🎯 Goals: {completed_goals}/{total_goals} completed"""
        
        if total_goals > 0:
            result += f" ({completed_goals/total_goals*100:.0f}%)"
        
        return result
    
    def get_week_stats(self):
        """Get this week's productivity stats"""
        today = datetime.now()
        week_start = today - timedelta(days=today.weekday())
        
        study_time = 0
        coding_time = 0
        
        for i in range(7):
            date = (week_start + timedelta(days=i)).strftime("%Y-%m-%d")
            study_time += sum(s["duration"] for s in self.data["study_sessions"] if s["date"] == date)
            coding_time += sum(s["duration"] for s in self.data["coding_sessions"] if s["date"] == date)
        
        result = f"""📊 This Week's Productivity:

📚 Study Time: {study_time:.0f} minutes ({study_time/60:.1f} hours)
💻 Coding Time: {coding_time:.0f} minutes ({coding_time/60:.1f} hours)
⏱️  Total Time: {(study_time + coding_time):.0f} minutes ({(study_time + coding_time)/60:.1f} hours)
📈 Daily Average: {(study_time + coding_time)/7:.0f} minutes"""
        
        return result
    
    def get_subject_breakdown(self):
        """Get breakdown by subject/project"""
        today = datetime.now().strftime("%Y-%m-%d")
        
        # Study subjects
        subjects = {}
        for session in self.data["study_sessions"]:
            if session["date"] == today:
                subject = session["subject"]
                subjects[subject] = subjects.get(subject, 0) + session["duration"]
        
        # Coding projects
        projects = {}
        for session in self.data["coding_sessions"]:
            if session["date"] == today:
                project = session["project"]
                projects[project] = projects.get(project, 0) + session["duration"]
        
        result = "📊 Today's Breakdown:\n\n"
        
        if subjects:
            result += "📚 Study:\n"
            for subject, time in sorted(subjects.items(), key=lambda x: x[1], reverse=True):
                result += f"  • {subject}: {time:.0f} min\n"
        
        if projects:
            result += "\n💻 Coding:\n"
            for project, time in sorted(projects.items(), key=lambda x: x[1], reverse=True):
                result += f"  • {project}: {time:.0f} min\n"
        
        if not subjects and not projects:
            result += "No activity today yet!"
        
        return result
    
    # ============ COMMAND HANDLER ============
    def execute_command(self, command):
        """Execute productivity tracking command"""
        cmd = command.lower()
        
        # Study tracking
        if "start study" in cmd or "begin study" in cmd:
            subject = cmd.replace("start study", "").replace("begin study", "").strip()
            return self.start_study(subject if subject else "General")
        
        elif "stop study" in cmd or "end study" in cmd:
            return self.stop_study()
        
        elif "log study" in cmd:
            # Extract subject and minutes
            import re
            match = re.search(r'(\d+)\s*min', cmd)
            if match:
                minutes = int(match.group(1))
                subject = cmd.replace("log study", "").replace(f"{minutes} min", "").replace("minutes", "").strip()
                return self.log_study(subject if subject else "General", minutes)
        
        # Coding tracking
        elif "start coding" in cmd or "begin coding" in cmd:
            project = cmd.replace("start coding", "").replace("begin coding", "").strip()
            return self.start_coding(project if project else "General")
        
        elif "stop coding" in cmd or "end coding" in cmd:
            return self.stop_coding()
        
        elif "log coding" in cmd:
            # Extract project and minutes
            import re
            match = re.search(r'(\d+)\s*min', cmd)
            if match:
                minutes = int(match.group(1))
                project = cmd.replace("log coding", "").replace(f"{minutes} min", "").replace("minutes", "").strip()
                return self.log_coding(project if project else "General", minutes)
        
        # Goals
        elif "add goal" in cmd or "new goal" in cmd:
            goal_text = cmd.replace("add goal", "").replace("new goal", "").strip()
            if goal_text:
                return self.add_goal(goal_text)
            return "❌ Please specify a goal"
        
        elif "complete goal" in cmd or "done goal" in cmd:
            import re
            match = re.search(r'(\d+)', cmd)
            if match:
                index = int(match.group(1)) - 1
                return self.complete_goal(index)
            return "❌ Specify goal number (e.g., 'complete goal 1')"
        
        elif "list goals" in cmd or "show goals" in cmd or "my goals" in cmd:
            return self.list_goals()
        
        # Statistics
        elif "today stats" in cmd or "today's stats" in cmd or "productivity today" in cmd:
            return self.get_today_stats()
        
        elif "week stats" in cmd or "weekly stats" in cmd or "this week" in cmd:
            return self.get_week_stats()
        
        elif "breakdown" in cmd or "subject breakdown" in cmd:
            return self.get_subject_breakdown()
        
        # Focus sessions
        elif "start focus" in cmd or "begin focus" in cmd or "focus session" in cmd:
            import re
            # Extract task and duration
            task = cmd.replace("start focus", "").replace("begin focus", "").replace("focus session", "").strip()
            duration = 25  # default
            
            # Check for duration
            match = re.search(r'(\d+)\s*min', task)
            if match:
                duration = int(match.group(1))
                task = task.replace(match.group(0), "").strip()
            
            if not task:
                task = "Work"
            
            return self.start_focus(task, duration)
        
        elif "stop focus" in cmd or "end focus" in cmd or "finish focus" in cmd:
            return self.stop_focus()
        
        elif "focus status" in cmd or "focus timer" in cmd or "check focus" in cmd:
            return self.focus_status()
        
        elif "focus history" in cmd or "focus sessions" in cmd:
            return self.get_focus_history()
        
        return None

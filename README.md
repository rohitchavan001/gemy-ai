# 🤖 Gemy AI Assistant

Your personal AI assistant with voice control, productivity tracking, and focus timer.

## 🚀 Quick Start

```bash
.\run_app.bat
```

## ✨ Features

### 💬 AI Chat
- Powered by Groq API (free)
- Natural conversation
- Voice input/output
- Chat history saved

### 🎯 Focus Timer
1. Click "📊 Productivity" button
2. Enter task name
3. Set duration (5-120 minutes)
4. Click "▶ START FOCUS SESSION"
5. Timer appears in top-right corner

### 📊 Productivity Tracking
- Study session tracking
- Coding session tracking
- Daily goals management
- Statistics and history

### 🎤 Voice Control
- Click "🎤 Voice" button
- Speak your command
- AI responds with voice

### 🔧 System Control
- Open applications
- Check battery/CPU/memory
- System information
- File operations

## 📝 Commands

### Focus Timer:
```
"start focus Deep Work 60 min"
"focus status"
"stop focus"
```

### Productivity:
```
"start study Math"
"stop study"
"add goal Complete homework"
"today stats"
```

### System:
```
"open calculator"
"battery"
"cpu"
"memory"
```

### Advanced:
```
"screenshot"
"calculate 25 * 4"
"weather"
"random fact"
```

## 🎮 Usage

### Focus Session:
1. Click "📊 Productivity"
2. Dialog appears with task input and slider
3. Adjust duration (drag slider)
4. Click "▶ START FOCUS SESSION"
5. Timer widget shows:
   - Task name
   - Elapsed time (large display)
   - Target time
   - Remaining time
6. Click "■ STOP & SAVE" when done

### Voice Chat:
1. Click "🎤 Voice" button
2. Speak your message
3. AI responds
4. Toggle "🔊 Sound" for voice output

## 🔑 Setup

### API Key:
Set in `run_app.bat`:
```
set GROQ_API_KEY=your-key-here
```

Get free key: https://console.groq.com/keys

### Install Dependencies:
```bash
pip install -r requirements.txt
```

## 📁 Files

- `ui_app.py` - Main GUI application
- `chat_app.py` - AI chat logic
- `productivity_tracker.py` - Focus timer & tracking
- `command_handler.py` - Command processing
- `advanced_features.py` - Extra features
- `laptop_control.py` - System control

## 🎯 Focus Timer Widget

Modern floating window showing:
- 🎯 Task name (header)
- ⏱️ Elapsed time (42pt, green)
- 📊 Target time (box)
- ⏳ Remaining time (box)
- 🔴 STOP & SAVE button

Updates every second, stays on top, closes when you click STOP.

## 💡 Tips

- Press Enter in focus dialog to start
- Timer stays open until manually closed
- Actual time worked is saved (not just target)
- Use voice for hands-free operation
- Check "today stats" for productivity summary

## 🚀 Run Options

- `.\run_app.bat` - Main GUI app
- `.\run_desktop_app.bat` - Always-on desktop app
- `.\run_advanced_wake.bat` - Wake word detection
- `python web_app.py` - Web version

## 📊 Productivity Commands

```
start focus [task] [X min]  - Start focus session
focus status                - Check running timer
stop focus                  - End session
focus history               - View today's sessions

start study [subject]       - Begin study session
stop study                  - End study session
log study [subject] X min   - Log past session

start coding [project]      - Begin coding session
stop coding                 - End coding session

add goal [text]             - Add daily goal
list goals                  - Show today's goals
complete goal [number]      - Mark goal done

today stats                 - Today's productivity
week stats                  - This week's summary
breakdown                   - Time by subject/project
```

## ✅ Status

All features working and tested. Ready to use!

---

**Gemy AI Assistant** - Focus, Track, Achieve! 🎯

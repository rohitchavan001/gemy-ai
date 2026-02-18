import subprocess
import platform
import webbrowser

class MusicController:
    def __init__(self):
        self.system = platform.system()
    
    def play_pause(self):
        """Play/pause music"""
        try:
            if self.system == "Windows":
                # Send media key
                import pyautogui
                pyautogui.press('playpause')
                return "⏯️ Play/Pause toggled"
            return "Music control not supported on this system"
        except Exception as e:
            return f"❌ Error: {str(e)}"
    
    def next_track(self):
        """Next track"""
        try:
            if self.system == "Windows":
                import pyautogui
                pyautogui.press('nexttrack')
                return "⏭️ Next track"
            return "Music control not supported on this system"
        except Exception as e:
            return f"❌ Error: {str(e)}"
    
    def previous_track(self):
        """Previous track"""
        try:
            if self.system == "Windows":
                import pyautogui
                pyautogui.press('prevtrack')
                return "⏮️ Previous track"
            return "Music control not supported on this system"
        except Exception as e:
            return f"❌ Error: {str(e)}"
    
    def volume_up(self):
        """Increase volume"""
        try:
            if self.system == "Windows":
                import pyautogui
                for _ in range(2):  # Increase by 2 steps
                    pyautogui.press('volumeup')
                return "🔊 Volume up"
            return "Volume control not supported on this system"
        except Exception as e:
            return f"❌ Error: {str(e)}"
    
    def volume_down(self):
        """Decrease volume"""
        try:
            if self.system == "Windows":
                import pyautogui
                for _ in range(2):  # Decrease by 2 steps
                    pyautogui.press('volumedown')
                return "🔉 Volume down"
            return "Volume control not supported on this system"
        except Exception as e:
            return f"❌ Error: {str(e)}"
    
    def mute(self):
        """Mute/unmute"""
        try:
            if self.system == "Windows":
                import pyautogui
                pyautogui.press('volumemute')
                return "🔇 Mute toggled"
            return "Mute control not supported on this system"
        except Exception as e:
            return f"❌ Error: {str(e)}"
    
    def play_youtube(self, query):
        """Play music on YouTube"""
        try:
            search_url = f"https://www.youtube.com/results?search_query={query.replace(' ', '+')}"
            webbrowser.open(search_url)
            return f"🎵 Opening YouTube: {query}"
        except Exception as e:
            return f"❌ Error: {str(e)}"
    
    def play_spotify(self, query):
        """Open Spotify search"""
        try:
            search_url = f"https://open.spotify.com/search/{query.replace(' ', '%20')}"
            webbrowser.open(search_url)
            return f"🎵 Opening Spotify: {query}"
        except Exception as e:
            return f"❌ Error: {str(e)}"
    
    def execute_command(self, command):
        """Execute music commands"""
        cmd = command.lower()
        
        # Play/Pause
        if "play" in cmd and "pause" in cmd or "pause music" in cmd or "play music" in cmd:
            return self.play_pause()
        
        # Next track
        elif "next" in cmd and ("song" in cmd or "track" in cmd or "music" in cmd):
            return self.next_track()
        
        # Previous track
        elif "previous" in cmd and ("song" in cmd or "track" in cmd or "music" in cmd):
            return self.previous_track()
        
        # Volume controls
        elif "volume up" in cmd or "increase volume" in cmd:
            return self.volume_up()
        elif "volume down" in cmd or "decrease volume" in cmd:
            return self.volume_down()
        elif "mute" in cmd:
            return self.mute()
        
        # Play on YouTube
        elif "play on youtube" in cmd or "youtube play" in cmd:
            query = cmd.replace("play on youtube", "").replace("youtube play", "").strip()
            if query:
                return self.play_youtube(query)
            return "Usage: 'play on youtube song name'"
        
        # Play on Spotify
        elif "play on spotify" in cmd or "spotify play" in cmd:
            query = cmd.replace("play on spotify", "").replace("spotify play", "").strip()
            if query:
                return self.play_spotify(query)
            return "Usage: 'play on spotify song name'"
        
        return None

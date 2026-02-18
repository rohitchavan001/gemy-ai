import speech_recognition as sr
import threading
import time

class WakeWordDetector:
    def __init__(self, wake_word="hey gemy", callback=None):
        self.wake_word = wake_word.lower()
        self.callback = callback
        self.is_listening = False
        self.recognizer = sr.Recognizer()
        self.recognizer.energy_threshold = 4000  # Adjust for sensitivity
        self.recognizer.dynamic_energy_threshold = True
        self.thread = None
    
    def start(self):
        """Start listening for wake word"""
        if self.is_listening:
            return "Already listening for wake word"
        
        self.is_listening = True
        self.thread = threading.Thread(target=self._listen_loop, daemon=True)
        self.thread.start()
        return f"✅ Wake word activated! Say '{self.wake_word}' to start"
    
    def stop(self):
        """Stop listening for wake word"""
        self.is_listening = False
        if self.thread:
            self.thread.join(timeout=1)
        return "❌ Wake word detection stopped"
    
    def _listen_loop(self):
        """Continuous listening loop for wake word"""
        print(f"🎤 Listening for wake word: '{self.wake_word}'...")
        
        with sr.Microphone() as source:
            # Adjust for ambient noise once
            self.recognizer.adjust_for_ambient_noise(source, duration=1)
            
            while self.is_listening:
                try:
                    # Listen for audio
                    audio = self.recognizer.listen(source, timeout=1, phrase_time_limit=3)
                    
                    # Recognize speech
                    text = self.recognizer.recognize_google(audio).lower()
                    print(f"Heard: {text}")
                    
                    # Check if wake word detected
                    if self.wake_word in text:
                        print(f"✅ Wake word detected: '{text}'")
                        if self.callback:
                            self.callback()
                
                except sr.WaitTimeoutError:
                    # Timeout is normal, continue listening
                    continue
                except sr.UnknownValueError:
                    # Could not understand audio
                    continue
                except Exception as e:
                    print(f"Error: {e}")
                    time.sleep(0.5)
    
    def is_active(self):
        """Check if wake word detection is active"""
        return self.is_listening


# Test function
if __name__ == "__main__":
    def on_wake_word():
        print("🎉 Wake word detected! Starting voice input...")
    
    detector = WakeWordDetector(wake_word="hey gemy", callback=on_wake_word)
    print(detector.start())
    
    try:
        # Keep running
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        print("\nStopping...")
        detector.stop()




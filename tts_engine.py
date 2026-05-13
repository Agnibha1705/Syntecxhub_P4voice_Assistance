import pyttsx3
import threading

class TTSEngine:
    def __init__(self, rate: int = 175, volume: float = 1.0):
        self._engine = pyttsx3.init()
        self._engine.setProperty("rate", rate)
        self._engine.setProperty("volume", volume)
        self._lock = threading.Lock()

        voices = self._engine.getProperty("voices")
        for voice in voices:
            if "female" in voice.name.lower() or "Liza" in voice.name.lower():
                self._engine.setProperty("voice", voice.id)
                break

    def speak(self, text: str):
        print(f"[Assistant] {text}")
        with self._lock:
            self._engine.say(text)
            self._engine.runAndWait()
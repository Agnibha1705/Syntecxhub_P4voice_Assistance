import speech_recognition as sr
from tts_engine import TTSEngine
from commands import process_command

SAMPLE_COMMANDS = """
  YOUR PERSONAL VOICE ASSISTANT                 
                                                  
  Sample Commands I can listen:                                
  • "What time is it?"                            
  • "What is today's date?"                       
  • "Search for Python tutorials"                
  • "Open calculator"                             
  • "Open notepad"                               
  • "Play lo-fi music on YouTube" 
  • "Play the first song"
  • "open Instagram" 
  • "Weather in Kolkata"                          
 • "Tell me a joke"                              
  • "Quit" / "Exit" / "Stop" 
"""
def listen(recognizer: sr.Recognizer, mic: sr.Microphone) -> str | None:
    with mic as source:
        print("\nTell Me Listening Buddy ..(speak now)")
        recognizer.adjust_for_ambient_noise(source, duration=0.5)
        try:
            audio = recognizer.listen(source, timeout=6, phrase_time_limit=8)
        except sr.WaitTimeoutError:
            print("[Oh NO! Timeout] I'm Sorry :-( No speech detected.")
            return None

    for engine, kwargs in [
        ("google", {}),
        ("sphinx", {}),
    ]:
        try:
            text = getattr(recognizer, f"recognize_{engine}")(audio, **kwargs)
            print(f"[You just said] {text}")
            return text
        except sr.UnknownValueError:
            return None         
        except sr.RequestError:
            continue            
        except Exception:
            continue

    return None


def main():
    print(SAMPLE_COMMANDS)

    tts = TTSEngine()
    recognizer = sr.Recognizer()
    recognizer.energy_threshold = 300     
    recognizer.dynamic_energy_threshold = True

    try:
        mic = sr.Microphone()
    except OSError:
        print(" No microphone found! Can you Please connect a microphone and retry.")
        return

    tts.speak("Hello! Always at your service Buddy!! Tell me how can I help you?")

    while True:
        command = listen(recognizer, mic)

        if command is None:
            tts.speak("I didn't catch that. Could you please repeat?")
            continue

        if any(word in command.lower() for word in ["quit", "exit", "stop", "goodbye", "bye"]):
            tts.speak("Goodbye! Have a great day,take care buddy!")
            break

        try:
            response = process_command(command)
            tts.speak(response)
        except Exception as e:
            print(f"[Error] {e}")
            tts.speak("Sorry, something went wrong while processing your command.")


if __name__ == "__main__":
    main()
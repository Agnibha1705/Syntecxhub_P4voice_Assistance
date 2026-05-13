import webbrowser
import subprocess
import datetime
import platform
import os

def get_time():
    now = datetime.datetime.now()
    return f"The current time is {now.strftime('%I:%M %p')}"

def get_date():
    today = datetime.date.today()
    return f"Today is {today.strftime('%B %d, %Y')}"

def search_web(query):
    search_url = f"https://www.google.com/search?q={query.replace(' ', '+')}"
    webbrowser.open(search_url)
    return f"Searching the web for: {query}"

def open_youtube(query=""):
    if query:
        url = f"https://www.youtube.com/results?search_query={query.replace(' ', '+')}"
    else:
        url = "https://www.youtube.com"
    webbrowser.open(url)
    return f"Opening YouTube{' for ' + query if query else ''}"

def open_calculator():
    system = platform.system()
    try:
        if system == "Windows":
            subprocess.Popen("calc")
        elif system == "Darwin":
            subprocess.Popen(["open", "-a", "Calculator"])
        else:
            subprocess.Popen("gnome-calculator")
        return "Opening calculator"
    except Exception:
        return "Sorry, I couldn't open the calculator on your system."

def open_notepad():
    system = platform.system()
    try:
        if system == "Windows":
            subprocess.Popen("notepad")
        elif system == "Darwin":
            subprocess.Popen(["open", "-a", "TextEdit"])
        else:
            subprocess.Popen("gedit")
        return "Opening notepad"
    except Exception:
        return "Sorry, I couldn't open a text editor."

def tell_joke():
    jokes = [
        "Why do programmers prefer dark mode? Because light attracts bugs!",
        "Why did the developer go broke? Because he used up all his cache!",
        "I told my computer I needed a break. Now it won't stop sending me Kit-Kat ads.",
    ]
    import random
    return random.choice(jokes)

def get_weather(city="your city"):
    webbrowser.open(f"https://www.google.com/search?q=weather+{city.replace(' ', '+')}")
    return f"Opening weather information for {city}"

COMMAND_MAP = [
    
    (["what time", "current time", "tell me the time"], get_time, None),
    (["what date", "today's date", "current date"], get_date, None),
    (["open calculator", "launch calculator"], open_calculator, None),
    (["open notepad", "open notes", "text editor"], open_notepad, None),
    (["tell me a joke", "say a joke", "joke"], tell_joke, None),
    (["search for", "search", "google"], search_web, "after_keyword"),
    (["play", "youtube"], open_youtube, "after_keyword"),
    (["weather in", "weather for", "weather"], get_weather, "after_keyword"),
    (["open youtube"], open_youtube, None),
]

def extract_arg(command: str, keywords: list) -> str:
    command_lower = command.lower()
    for kw in sorted(keywords, key=len, reverse=True):
        if kw in command_lower:
            idx = command_lower.find(kw) + len(kw)
            return command[idx:].strip()
    return ""

def process_command(command: str) -> str:
    command_lower = command.lower()

    for keywords, handler, arg_mode in COMMAND_MAP:
        for kw in keywords:
            if kw in command_lower:
                if arg_mode == "after_keyword":
                    arg = extract_arg(command, keywords)
                    return handler(arg) if arg else handler()
                else:
                    return handler()

    return search_web(command)
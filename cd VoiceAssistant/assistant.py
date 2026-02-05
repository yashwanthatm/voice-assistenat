import pyttsx3
import speech_recognition as sr
import datetime
import webbrowser
import os
import time

# ========== TEXT TO SPEECH ==========
engine = pyttsx3.init()
engine.setProperty("rate", 170)
engine.setProperty("volume", 1.0)

def speak(text):
    print("Assistant:", text)
    engine.say(text)
    engine.runAndWait()

# ========== SPEECH TO TEXT ==========
def take_command():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        r.adjust_for_ambient_noise(source, duration=0.5)
        try:
            audio = r.listen(source, timeout=5, phrase_time_limit=5)
        except:
            return "none"

    try:
        print("Recognizing...")
        command = r.recognize_google(audio, language="en-in")
        print("You said:", command)
        return command.lower()
    except:
        return "none"

# ========== GREETING ==========
def wish_me():
    hour = datetime.datetime.now().hour
    if hour < 12:
        speak("Good morning Yashwantha")
    elif hour < 18:
        speak("Good afternoon Yashwantha")
    else:
        speak("Good evening Yashwantha")

    speak("I am your voice assistant. How can I help you?")

# ========== MAIN ==========
wish_me()

while True:
    command = take_command()

    if command == "none":
        continue

    # TIME
    if "time" in command:
        now = datetime.datetime.now().strftime("%I:%M %p")
        speak(f"The time is {now}")

    # DATE
    elif "date" in command:
        today = datetime.datetime.now().strftime("%d %B %Y")
        speak(f"Today's date is {today}")

    # GOOGLE
    elif "google" in command:
        speak("Opening Google")
        webbrowser.open("https://www.google.com")

    # YOUTUBE
    elif "youtube" in command:
        speak("Opening YouTube")
        webbrowser.open("https://www.youtube.com")

    # CHATGPT
    elif "chat gpt" in command or "chatgpt" in command:
        speak("Opening ChatGPT")
        webbrowser.open("https://chat.openai.com")

    # CALCULATOR
    elif "calculator" in command or "calc" in command:
        speak("Opening Calculator")
        os.system("calc")

    # EXIT
    elif "exit" in command or "quit" in command or "stop" in command:
        speak("Goodbye Yashwantha. Assistant stopped.")
        break

    else:
        speak("Sorry, I don't understand that command yet.")

    time.sleep(1)




import pyttsx3

engine = pyttsx3.init("sapi5")
voices = engine.getProperty("voices")
engine.setProperty("voice", voices[0].id)
engine.setProperty("rate", 170)

print("Speaking now...")
engine.say("Hello Yashwantha. If you hear this, text to speech is working.")
engine.runAndWait()
print("Done")

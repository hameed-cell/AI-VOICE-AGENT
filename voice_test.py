import pyttsx3

engine = pyttsx3.init()
voices = engine.getProperty('voices')
print("Available voices:")
for i, v in enumerate(voices):
    print(i, v.name)

engine.setProperty('voice', voices[0].id)  # 0 ya 1 try karo
engine.say("Hello! This is a voice test.")
engine.runAndWait()

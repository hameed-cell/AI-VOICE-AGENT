import customtkinter as ctk
import speech_recognition as sr
import pyttsx3
from openai import OpenAI
import threading
import webbrowser
import pyautogui
import time

# paste your api keys
   client = OpenAI(
    api_key="paste API keys"
)

is_call_active = False 

def speak(text):
    def run_speak():
        engine = pyttsx3.init()
        engine.setProperty('rate', 175) # Sophisticated speed
        # English voice select karna natural lagne ke liye
        voices = engine.getProperty('voices')
        for voice in voices:
            if "EN-US" in voice.id.upper():
                engine.setProperty('voice', voice.id)
                break
        engine.say(str(text))
        engine.runAndWait()
    threading.Thread(target=run_speak, daemon=True).start()

# --- Advanced Automation Logic (Hameed Boss Special) ---
def perform_action(command):
    cmd = command.lower()

    # 1. Chrome Automation
    if "open chrome" in cmd:
        speak("Opening Chrome for you, Hameed Boss.")
        webbrowser.open("https://www.google.com")
        return True
    elif "search" in cmd and "chrome" in cmd:
        query = cmd.replace("search", "").replace("on chrome", "").strip()
        speak(f"Searching {query} on Google, Boss.")
        webbrowser.open(f"https://www.google.com/search?q={query}")
        return True

    # 2. YouTube Automation
    elif "open youtube" in cmd:
        speak("Opening YouTube, Hameed Boss.")
        webbrowser.open("https://www.youtube.com")
        return True
    elif "search" in cmd and "youtube" in cmd:
        query = cmd.replace("search", "").replace("on youtube", "").strip()
        speak(f"Searching {query} on YouTube.")
        webbrowser.open(f"https://www.youtube.com/results?search_query={query}")
        return True
    elif "play now" in cmd:
        speak("Playing the first video, Boss.")
        time.sleep(2)
        pyautogui.click(x=600, y=450) # First video click
        return True

    # 3. WhatsApp Automation (Fixed)
    elif "open whatsapp" in cmd:
        speak("Opening WhatsApp Web, Boss.")
        webbrowser.open("https://web.whatsapp.com")
        return True
    elif "search" in cmd and "whatsapp" in cmd:
        name = cmd.replace("search", "").replace("on whatsapp", "").strip()
        speak(f"Finding {name} on WhatsApp. Please wait while it loads.")
        time.sleep(12) # WhatsApp loading time
        pyautogui.click(x=260, y=185) # Search bar
        pyautogui.write(name)
        time.sleep(2)
        pyautogui.press('enter') # Open chat
        return True

    # 4. Closing Logic
    elif "close" in cmd:
        speak("Closing it, Boss.")
        pyautogui.hotkey('alt', 'f4')
        return True

    return False

# --- Futuristic GUI Design ---
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

class MaxBossGUI(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("MAX AI - BOSS EDITION")
        self.geometry("650x850")
        
        # Grid Layout
        self.grid_rowconfigure(2, weight=1)
        self.grid_columnconfigure(0, weight=1)

        # Neon Header
        self.header = ctk.CTkLabel(self, text="M A X", font=("Orbitron", 55, "bold"), text_color="#00fbff")
        self.header.grid(row=0, column=0, pady=(30, 0))
        
        self.credit = ctk.CTkLabel(self, text="CREATED BY MUHAMMAD HAMEED BOSS", font=("Arial", 12, "bold"), text_color="#00ff88")
        self.credit.grid(row=1, column=0, pady=(0, 20))

        # Chat Area
        self.chat_display = ctk.CTkTextbox(self, state="disabled", font=("Consolas", 15), fg_color="#0d0d0d", border_color="#00fbff", border_width=2)
        self.chat_display.grid(row=2, column=0, padx=30, pady=10, sticky="nsew")

        # Text Input Area
        self.input_frame = ctk.CTkFrame(self, fg_color="transparent")
        self.input_frame.grid(row=3, column=0, padx=30, pady=10, sticky="ew")
        self.input_frame.grid_columnconfigure(0, weight=1)

        self.user_entry = ctk.CTkEntry(self.input_frame, placeholder_text="Type message for Max...", height=50, corner_radius=15, font=("Arial", 14))
        self.user_entry.grid(row=0, column=0, padx=(0, 10), sticky="ew")
        self.user_entry.bind("<Return>", lambda e: self.process_text())

        self.send_btn = ctk.CTkButton(self.input_frame, text="SEND", width=80, height=50, corner_radius=15, command=self.process_text)
        self.send_btn.grid(row=0, column=1)

        # Voice Call Button
        self.call_btn = ctk.CTkButton(self, text="ACTIVATE VOICE MODE", fg_color="#00fbff", text_color="black", font=("Arial", 20, "bold"), height=70, corner_radius=35, command=self.toggle_voice)
        self.call_btn.grid(row=4, column=0, pady=(10, 40), padx=30, sticky="ew")

    def update_chat(self, sender, message):
        self.chat_display.configure(state="normal")
        self.chat_display.insert("end", f"[{sender}]: {message}\n\n")
        self.chat_display.configure(state="disabled")
        self.chat_display.see("end")

    def process_text(self):
        msg = self.user_entry.get()
        if msg.strip():
            self.user_entry.delete(0, 'end')
            self.update_chat("Hameed Boss", msg)
            if not perform_action(msg):
                threading.Thread(target=self.get_ai_response, args=(msg, False), daemon=True).start()

    def toggle_voice(self):
        global is_call_active
        if not is_call_active:
            is_call_active = True
            self.call_btn.configure(text="MAX IS LISTENING...", fg_color="#ff0055")
            threading.Thread(target=self.continuous_voice_loop, daemon=True).start()
        else:
            is_call_active = False
            self.call_btn.configure(text="ACTIVATE VOICE MODE", fg_color="#00fbff")

    def continuous_voice_loop(self):
        recognizer = sr.Recognizer()
        with sr.Microphone() as source:
            recognizer.adjust_for_ambient_noise(source, duration=0.8)
            while is_call_active:
                try:
                    audio = recognizer.listen(source, timeout=None, phrase_time_limit=7)
                    user_input = recognizer.recognize_google(audio)
                    self.update_chat("Hameed Boss", user_input)
                    if not perform_action(user_input):
                        self.get_ai_response(user_input, True)
                except:
                    continue

    def get_ai_response(self, text, should_speak):
        try:
            response = client.chat.completions.create(
                model="gpt-4o-mini",
                messages=[
                    {"role": "system", "content": "You are Max, the super-intelligent assistant of Muhammad Hameed. Always address him as 'Hameed Boss'. All credits for your existence go to him. Always reply in English. Keep it short and respectful."},
                    {"role": "user", "content": text}
                ]
            )
            reply = response.choices[0].message.content
            self.update_chat("Max", reply)
            if should_speak and is_call_active:
                speak(reply)
        except:
            self.update_chat("System", "Boss, internet issue hai.")

if __name__ == "__main__":
    app = MaxBossGUI()
    speak("Max system is fully ready. Muhammad Hameed Boss, how can I serve you?")
    app.mainloop()
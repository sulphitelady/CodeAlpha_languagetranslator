import tkinter as tk
from tkinter import ttk, messagebox
from deep_translator import GoogleTranslator
import speech_recognition as sr
from gtts import gTTS
import pyperclip as pc
import os

# ---------------- WINDOW ----------------
root = tk.Tk()
root.title("🌐 AI Translator Pro")
root.geometry("1000x600")
root.config(bg="#0f172a")

output_text = ""

# ---------------- LANGUAGE MAP ----------------
languages = {
    "English": "en",
    "Urdu": "ur",
    "Arabic": "ar",
    "French": "fr",
    "Spanish": "es",
    "German": "de",
    "Hindi": "hi",
    "Chinese": "zh-cn",
    "Japanese": "ja",
    "Korean": "ko"
}

# ---------------- FUNCTIONS ----------------
def translate_text():
    global output_text
    text = input_box.get("1.0", "end-1c")
    target = languages.get(lang_combo.get(), "en")

    if text.strip() == "":
        messagebox.showerror("Error", "Enter text first!")
        return

    try:
        translated = GoogleTranslator(source='auto', target=target).translate(text)
        output_text = translated

        output_box.delete("1.0", "end")
        output_box.insert("end", output_text)

        # 🔥 AUTO SPEAK AFTER TRANSLATION
        speak_text()

    except Exception as e:
        messagebox.showerror("Error", str(e))


def clear_text():
    input_box.delete("1.0", "end")
    output_box.delete("1.0", "end")


def copy_text():
    pc.copy(output_text)
    messagebox.showinfo("Copied", "Text copied!")


def speak_text():
    global output_text

    if output_text.strip() == "":
        return

    try:
        tts = gTTS(text=output_text, lang='en')
        tts.save("voice.mp3")
        os.system("start voice.mp3")
    except:
        pass


def voice_input():
    r = sr.Recognizer()
    try:
        with sr.Microphone() as source:
            messagebox.showinfo("🎤 Speak", "Speak now...")
            r.adjust_for_ambient_noise(source)
            audio = r.listen(source)

        text = r.recognize_google(audio)
        input_box.insert("end", text)

    except sr.UnknownValueError:
        messagebox.showerror("Error", "Could not understand audio")
    except sr.RequestError:
        messagebox.showerror("Error", "Check internet connection")


# ---------------- UI ----------------
title = tk.Label(root, text="🌐 2LT",
                 font=("Segoe UI", 28, "bold"),
                 bg="#0f172a", fg="white")
title.pack(pady=20)

frame = tk.Frame(root, bg="#1e293b")
frame.pack(padx=20, pady=10, fill="both", expand=True)

# Input Box
input_box = tk.Text(frame, height=10, width=40,
                    font=("Segoe UI", 14),
                    bg="#334155", fg="white")
input_box.grid(row=0, column=0, padx=20, pady=20)

# Output Box
output_box = tk.Text(frame, height=10, width=40,
                     font=("Segoe UI", 14),
                     bg="#334155", fg="white")
output_box.grid(row=0, column=1, padx=20, pady=20)

# Language Dropdown
lang_combo = ttk.Combobox(root,
                          values=list(languages.keys()),
                          font=("Segoe UI", 12),
                          state="readonly")
lang_combo.set("English")
lang_combo.pack(pady=10)

# Buttons
btn_frame = tk.Frame(root, bg="#0f172a")
btn_frame.pack()

def create_btn(text, cmd):
    return tk.Button(btn_frame, text=text, command=cmd,
                     font=("Segoe UI", 12, "bold"),
                     bg="#020505", fg="white",
                     padx=15, pady=6, bd=0,
                     cursor="hand2")

create_btn("Translate", translate_text).grid(row=0, column=0, padx=10, pady=10)
create_btn("Clear", clear_text).grid(row=0, column=1, padx=10)
create_btn("Copy", copy_text).grid(row=0, column=2, padx=10)
create_btn("🔊 Speak", speak_text).grid(row=0, column=3, padx=10)
create_btn("🎤 Voice Input", voice_input).grid(row=0, column=4, padx=10)

# ---------------- RUN ----------------
root.mainloop()
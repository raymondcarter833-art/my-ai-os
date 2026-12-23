import json
import subprocess
import threading
import time
import tkinter as tk
from tkinter import scrolledtext
import urllib.request

MODEL = "llama3.2:1b"
URL = "http://localhost:11434/api/generate"

APPS = {
    "firefox": "firefox-esr",
    "browser": "firefox-esr",
    "terminal": "xfce4-terminal",
    "file manager": "thunar",
    "files": "thunar",
}


def handle_command(text):
    t = text.lower().strip().rstrip("?.!")
    if t.startswith("open "):
        name = t[5:].strip()
        for key, cmd in APPS.items():
            if key in name:
                try:
                    subprocess.Popen([cmd])
                    return "Opening " + key + "..."
                except Exception:
                    return "I could not open " + key + "."
        return "I don't know how to open that yet."
    if t in ("time", "what time is it", "what is the time", "what's the time"):
        return "It is " + time.strftime("%H:%M") + "."
    return None


def ask(prompt):
    body = json.dumps({"model": MODEL, "prompt": prompt, "stream": False}).encode()
    req = urllib.request.Request(URL, data=body, headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=300) as r:
        return json.loads(r.read())["response"]


class App:
    def __init__(self, root):
        root.title("AI Assistant")
        root.geometry("500x600")
        self.box = scrolledtext.ScrolledText(root, wrap="word", state="disabled")
        self.box.pack(fill="both", expand=True, padx=8, pady=8)
        self.entry = tk.Entry(root)
        self.entry.pack(fill="x", padx=8, pady=(0, 8))
        self.entry.bind("<Return>", self.send)
        self.entry.focus()
        self.show("Assistant: Hi! Ask me anything, or say 'open firefox'.")

    def show(self, text):
        self.box.config(state="normal")
        self.box.insert("end", text + "\n")
        self.box.config(state="disabled")
        self.box.see("end")

    def send(self, event=None):
        text = self.entry.get().strip()
        if not text:
            return
        self.entry.delete(0, "end")
        self.show("You: " + text)
        threading.Thread(target=self.reply, args=(text,), daemon=True).start()

    def reply(self, text):
        answer = handle_command(text)
        if answer is None:
            try:
                answer = ask(text)
            except Exception:
                answer = "My AI brain is not installed yet."
        self.box.after(0, self.show, "Assistant: " + answer)


root = tk.Tk()
App(root)
root.mainloop()

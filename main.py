# Simple app that displays a random word, user types the word, 
# then app checks the spelling. If correct, app pronounces the word
# again and then displays and reads the definition.

import tkinter as tk
import subprocess
import random
from pathlib import Path

#-- Load words from word.txt file at root --#
word_list = []

# Read words.txt
with open(Path(__file__).with_name("words.txt"), "r", encoding="utf-8") as file:
    for line in file:
        line = line.strip()
        if ", " in line: # Safeguard
            word, definition = line.split(", ", 1)
            word_list.append((word, definition))


#-- Window Setup --#
root = tk.Tk()
root.title("Word Game")
root.attributes("-fullscreen", True)
root.bind("<Escape>", lambda event:root.destroy())

#-- Widgets --#
word_label = tk.Label(root, text=word.upper(), font=("Comic Sans MS", 96, "bold"))
word_label.pack(pady=40)

definition_label = tk.Label(root, text=definition, font=("Comic Sans MS", 24, "italic"))
definition_label.pack(pady=40)

# Create typing box
entry_box = tk.Entry(root, font=("Comic Sans MS", 16), width="16")
entry_box.pack(pady=50)

check_btn = tk.Button(root, text="Check!")
check_btn.pack()

#Speaks the word and definition
current = None

def speak(text):
    global current
    if current and current.poll() is None:
        current.terminate() #cuts off current sound

    #Speech Setup
    current = subprocess.Popen(["say", "-r", "160", text])

#Says the letters as they're typed
def say_letter(event):
    if event.char.isalpha():
        speak(event.char.lower())

#Gets User's Next Word
def next_word():
    global word, definition
    word, definition = random.choice(word_list)
    word_label.config(text=word.upper())
    definition_label.config(text="")
    entry_box.delete(0, tk.END)
    speak(word)

#Checks User's Input
def check_input(event=None):
    typed_text = entry_box.get().strip().lower()
    if typed_text == word.lower():
        if definition_label.cget("text"):
            return #ignores extra button presses after solved
        definition_label.config(text=definition.upper())
        speak(f"{word}. {definition}")
        root.after(3000, next_word)
    else:
        entry_box.delete(0, tk.END) #try again
        speak(word)

entry_box.bind("<KeyRelease>", say_letter)
entry_box.bind("<Return>", check_input)
check_btn.config(command=check_input)
text_var = tk.StringVar()
text_var.trace_add("write", lambda *args: text_var.set(text_var.get().upper()))
entry_box.config(textvariable=text_var)

entry_box.focus_force()
root.after(500, lambda: speak(word))
next_word()
root.mainloop()


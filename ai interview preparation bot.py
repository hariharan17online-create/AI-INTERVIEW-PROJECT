import tkinter as tk
from tkinter import messagebox
import json

# ---------------- LOAD QUESTIONS ----------------

with open("questions.json", "r") as file:
    questions = json.load(file)

# ---------------- VARIABLES ----------------

current_question = 0
score = 0
time_left = 20

# ---------------- THEME ----------------

theme_mode = "dark"

THEMES = {
    "dark": {
        "bg": "#0f172a",
        "fg": "white",
        "accent": "#38bdf8",
        "btn": "#3b82f6",
        "option": "#1e293b"
    },
    "light": {
        "bg": "#f8fafc",
        "fg": "#0f172a",
        "accent": "#2563eb",
        "btn": "#2563eb",
        "option": "#e2e8f0"
    }
}

# ---------------- FUNCTIONS ----------------

def apply_theme():
    t = THEMES[theme_mode]

    root.configure(bg=t["bg"])
    start_frame.configure(bg=t["bg"])
    quiz_frame.configure(bg=t["bg"])
    result_frame.configure(bg=t["bg"])

    title.config(bg=t["bg"], fg=t["accent"])
    progress_label.config(bg=t["bg"], fg="#facc15")
    timer_label.config(bg=t["bg"], fg="#ef4444")
    question_label.config(bg=t["bg"], fg=t["fg"])
    result_label.config(bg=t["bg"], fg="#4ade80")

    start_btn.config(bg="#22c55e")
    next_btn.config(bg=t["btn"])
    theme_btn.config(bg="#f59e0b")

    for rb in options:
        rb.config(bg=t["option"], fg=t["fg"], selectcolor=t["option"])


def toggle_theme():
    global theme_mode
    theme_mode = "light" if theme_mode == "dark" else "dark"
    apply_theme()

# ---------------- START QUIZ ----------------

def start_quiz():
    start_frame.pack_forget()
    quiz_frame.pack(fill="both", expand=True)
    show_question()

# ---------------- SHOW QUESTION ----------------

def show_question():
    global time_left

    if current_question < len(questions):

        q = questions[current_question]

        progress_label.config(text=f"Question {current_question+1} / {len(questions)}")
        question_label.config(text=q["question"])

        option_var.set("")

        option_a.config(text=q["options"][0], value="A")
        option_b.config(text=q["options"][1], value="B")
        option_c.config(text=q["options"][2], value="C")
        option_d.config(text=q["options"][3], value="D")

        time_left = 20
        countdown()

    else:
        show_result()

# ---------------- TIMER ----------------

def countdown():
    global time_left

    timer_label.config(text=f"⏳ Time Left: {time_left} sec")

    if time_left > 0:
        time_left -= 1
        root.after(2000, countdown)
    else:
        next_question()

# ---------------- NEXT QUESTION ----------------

def next_question():
    global current_question, score

    selected = option_var.get()

    if current_question < len(questions):
        if selected == questions[current_question]["answer"]:
            score += 1

        current_question += 1
        show_question()

# ---------------- RESULT ----------------

def show_result():

    quiz_frame.pack_forget()

    percentage = (score / len(questions)) * 100

    if percentage >= 80:
        msg = "🎉 Excellent Performance!"
    elif percentage >= 60:
        msg = "😊 Good Job!"
    else:
        msg = "📚 Keep Practicing!"

    messagebox.showinfo(
        "Quiz Result",
        f"{msg}\n\nScore: {score}/{len(questions)}\nPercentage: {percentage:.2f}%"
    )

    result_frame.pack(fill="both", expand=True)

    result_label.config(text=f"""
🏆 QUIZ COMPLETED

Total Questions : {len(questions)}
Correct Answers : {score}
Percentage      : {percentage:.2f}%
""")

# ---------------- MAIN WINDOW ----------------

root = tk.Tk()
root.title("MCQ Quiz System")
root.geometry("750x550")

# ---------------- START SCREEN ----------------

start_frame = tk.Frame(root)
start_frame.pack(fill="both", expand=True)

title = tk.Label(start_frame, text="MCQ QUIZ SYSTEM", font=("Arial", 24, "bold"))
title.pack(pady=60)

start_btn = tk.Button(start_frame, text="▶ START QUIZ", font=("Arial", 14, "bold"), command=start_quiz)
start_btn.pack()

# Theme button

theme_btn = tk.Button(start_frame, text="🌓 Toggle Theme", font=("Arial", 12), command=toggle_theme)
theme_btn.pack(pady=10)

# ---------------- QUIZ SCREEN ----------------

quiz_frame = tk.Frame(root)

progress_label = tk.Label(quiz_frame, text="", font=("Arial", 14, "bold"))
progress_label.pack(pady=10)

timer_label = tk.Label(quiz_frame, text="", font=("Arial", 14, "bold"))
timer_label.pack()

question_label = tk.Label(quiz_frame, text="", font=("Arial", 16, "bold"), wraplength=650)
question_label.pack(pady=20)

option_var = tk.StringVar()

style_btn = {
    "font": ("Arial", 12),
    "anchor": "w",
    "width": 40
}

options = []

option_a = tk.Radiobutton(quiz_frame, variable=option_var, **style_btn)
option_b = tk.Radiobutton(quiz_frame, variable=option_var, **style_btn)
option_c = tk.Radiobutton(quiz_frame, variable=option_var, **style_btn)
option_d = tk.Radiobutton(quiz_frame, variable=option_var, **style_btn)

options = [option_a, option_b, option_c, option_d]

for opt in options:
    opt.pack(pady=5)

next_btn = tk.Button(quiz_frame, text="NEXT ▶", font=("Arial", 13, "bold"), command=next_question)
next_btn.pack(pady=25)

# ---------------- RESULT SCREEN ----------------

result_frame = tk.Frame(root)

result_label = tk.Label(result_frame, text="", font=("Arial", 16, "bold"), justify="center")
result_label.pack(pady=120)

# ---------------- APPLY DEFAULT THEME ----------------

apply_theme()

# ---------------- RUN ----------------

root.mainloop()

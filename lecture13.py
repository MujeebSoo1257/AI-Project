# ==========================================================
# SCIENTIFIC CALCULATOR USING PYTHON TKINTER
# 100% WORKING COMPLETE PROJECT
# ==========================================================

import tkinter as tk
from tkinter import messagebox
import math

# ==========================================================
# WINDOW
# ==========================================================

root = tk.Tk()
root.title("🧮 Scientific Calculator")
root.geometry("600x750")
root.configure(bg="#121212")
root.resizable(False, False)

# ==========================================================
# VARIABLES
# ==========================================================

expression = ""

# ==========================================================
# FUNCTIONS
# ==========================================================

def press(value):

    global expression

    expression += str(value)

    input_text.set(expression)

# ==========================================================

def clear():

    global expression

    expression = ""

    input_text.set("")

# ==========================================================

def backspace():

    global expression

    expression = expression[:-1]

    input_text.set(expression)

# ==========================================================

def equal():

    global expression

    try:

        result = str(eval(expression))

        input_text.set(result)

        expression = result

    except Exception:

        messagebox.showerror(
            "Error",
            "Invalid Expression"
        )

        expression = ""

        input_text.set("")

# ==========================================================
# SCIENTIFIC FUNCTIONS
# ==========================================================

def square():

    global expression

    try:

        result = eval(expression) ** 2

        input_text.set(result)

        expression = str(result)

    except:

        messagebox.showerror("Error", "Invalid Input")

# ==========================================================

def cube():

    global expression

    try:

        result = eval(expression) ** 3

        input_text.set(result)

        expression = str(result)

    except:

        messagebox.showerror("Error", "Invalid Input")

# ==========================================================

def sqrt():

    global expression

    try:

        result = math.sqrt(eval(expression))

        input_text.set(result)

        expression = str(result)

    except:

        messagebox.showerror("Error", "Invalid Input")

# ==========================================================

def factorial():

    global expression

    try:

        result = math.factorial(int(eval(expression)))

        input_text.set(result)

        expression = str(result)

    except:

        messagebox.showerror("Error", "Invalid Input")

# ==========================================================

def sin_func():

    global expression

    try:

        result = math.sin(math.radians(eval(expression)))

        input_text.set(result)

        expression = str(result)

    except:

        messagebox.showerror("Error", "Invalid Input")

# ==========================================================

def cos_func():

    global expression

    try:

        result = math.cos(math.radians(eval(expression)))

        input_text.set(result)

        expression = str(result)

    except:

        messagebox.showerror("Error", "Invalid Input")

# ==========================================================

def tan_func():

    global expression

    try:

        result = math.tan(math.radians(eval(expression)))

        input_text.set(result)

        expression = str(result)

    except:

        messagebox.showerror("Error", "Invalid Input")

# ==========================================================

def log_func():

    global expression

    try:

        result = math.log10(eval(expression))

        input_text.set(result)

        expression = str(result)

    except:

        messagebox.showerror("Error", "Invalid Input")

# ==========================================================

def ln_func():

    global expression

    try:

        result = math.log(eval(expression))

        input_text.set(result)

        expression = str(result)

    except:

        messagebox.showerror("Error", "Invalid Input")

# ==========================================================

def pi_value():

    press(math.pi)

# ==========================================================

def e_value():

    press(math.e)

# ==========================================================
# INPUT FIELD
# ==========================================================

input_text = tk.StringVar()

input_frame = tk.Frame(
    root,
    bg="#121212"
)

input_frame.pack(pady=20)

input_box = tk.Entry(
    input_frame,
    textvariable=input_text,
    font=("Arial", 28),
    width=24,
    bd=8,
    relief=tk.FLAT,
    justify="right",
    bg="#1f1f1f",
    fg="white",
    insertbackground="white"
)

input_box.grid(row=0, column=0)

# ==========================================================
# BUTTON FRAME
# ==========================================================

button_frame = tk.Frame(
    root,
    bg="#121212"
)

button_frame.pack()

# ==========================================================
# BUTTON STYLE
# ==========================================================

btn_font = ("Arial", 14, "bold")

# ==========================================================
# BUTTON CREATOR
# ==========================================================

def create_button(text, row, col, cmd, bg, fg="white"):

    btn = tk.Button(

        button_frame,

        text=text,

        width=6,

        height=2,

        font=btn_font,

        bg=bg,

        fg=fg,

        command=cmd

    )

    btn.grid(
        row=row,
        column=col,
        padx=5,
        pady=5
    )

# ==========================================================
# NUMBER BUTTONS
# ==========================================================

numbers = [

    ("7", 1, 0),
    ("8", 1, 1),
    ("9", 1, 2),

    ("4", 2, 0),
    ("5", 2, 1),
    ("6", 2, 2),

    ("1", 3, 0),
    ("2", 3, 1),
    ("3", 3, 2),

    ("0", 4, 0),
    (".", 4, 1)

]

for (text, row, col) in numbers:

    create_button(
        text,
        row,
        col,
        lambda t=text: press(t),
        "#333333"
    )

# ==========================================================
# OPERATOR BUTTONS
# ==========================================================

operators = [

    ("+", 1, 3),
    ("-", 2, 3),
    ("*", 3, 3),
    ("/", 4, 3)

]

for (text, row, col) in operators:

    create_button(
        text,
        row,
        col,
        lambda t=text: press(t),
        "orange",
        "black"
    )

# ==========================================================
# SPECIAL BUTTONS
# ==========================================================

create_button("=", 4, 2, equal, "green")
create_button("C", 5, 0, clear, "red")
create_button("⌫", 5, 1, backspace, "purple")
create_button("x²", 5, 2, square, "blue")
create_button("x³", 5, 3, cube, "blue")

# ==========================================================
# SCIENTIFIC BUTTONS
# ==========================================================

create_button("√", 6, 0, sqrt, "#444")
create_button("sin", 6, 1, sin_func, "#444")
create_button("cos", 6, 2, cos_func, "#444")
create_button("tan", 6, 3, tan_func, "#444")

create_button("log", 7, 0, log_func, "#555")
create_button("ln", 7, 1, ln_func, "#555")
create_button("π", 7, 2, pi_value, "#555")
create_button("e", 7, 3, e_value, "#555")

create_button("!", 8, 0, factorial, "#666")

# ==========================================================
# KEYBOARD SUPPORT
# ==========================================================

def keyboard(event):

    key = event.char

    if key in "0123456789+-*/.":

        press(key)

    elif key == "\r":

        equal()

    elif key == "\x08":

        backspace()

root.bind("<Key>", keyboard)

# ==========================================================
# FOOTER
# ==========================================================

footer = tk.Label(
    root,
    text="Python Tkinter Scientific Calculator 🧮",
    font=("Arial", 10),
    bg="#121212",
    fg="gray"
)

footer.pack(side=tk.BOTTOM, pady=10)

# ==========================================================
# RUN APP
# ==========================================================

root.mainloop()
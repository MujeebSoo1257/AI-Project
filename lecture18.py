import tkinter as tk
import math

# =========================
# WINDOW
# =========================
root = tk.Tk()
root.title("Scientific Calculator")
root.geometry("420x600")
root.configure(bg="black")

# =========================
# ENTRY
# =========================
expression = ""

entry = tk.Entry(
    root,
    font=("Arial", 22),
    bd=10,
    relief=tk.RIDGE,
    justify="right"
)
entry.pack(fill="both", ipadx=8, ipady=15, padx=10, pady=10)

# =========================
# FUNCTIONS
# =========================
def press(value):
    global expression
    expression += str(value)
    entry.delete(0, tk.END)
    entry.insert(tk.END, expression)

def clear():
    global expression
    expression = ""
    entry.delete(0, tk.END)

def equal():
    global expression
    try:
        result = str(eval(expression))
        entry.delete(0, tk.END)
        entry.insert(tk.END, result)
        expression = result
    except:
        entry.delete(0, tk.END)
        entry.insert(tk.END, "Error")
        expression = ""

# =========================
# SCIENTIFIC FUNCTIONS
# =========================
def sin_func():
    global expression
    try:
        result = str(math.sin(math.radians(float(expression))))
        entry.delete(0, tk.END)
        entry.insert(tk.END, result)
        expression = result
    except:
        entry.insert(tk.END, "Error")

def cos_func():
    global expression
    try:
        result = str(math.cos(math.radians(float(expression))))
        entry.delete(0, tk.END)
        entry.insert(tk.END, result)
        expression = result
    except:
        entry.insert(tk.END, "Error")

def tan_func():
    global expression
    try:
        result = str(math.tan(math.radians(float(expression))))
        entry.delete(0, tk.END)
        entry.insert(tk.END, result)
        expression = result
    except:
        entry.insert(tk.END, "Error")

def sqrt_func():
    global expression
    try:
        result = str(math.sqrt(float(expression)))
        entry.delete(0, tk.END)
        entry.insert(tk.END, result)
        expression = result
    except:
        entry.insert(tk.END, "Error")

def log_func():
    global expression
    try:
        result = str(math.log10(float(expression)))
        entry.delete(0, tk.END)
        entry.insert(tk.END, result)
        expression = result
    except:
        entry.insert(tk.END, "Error")

def pi_func():
    global expression
    expression += str(math.pi)
    entry.delete(0, tk.END)
    entry.insert(tk.END, expression)

# =========================
# BUTTONS FRAME
# =========================
frame = tk.Frame(root, bg="black")
frame.pack()

# =========================
# BUTTON LAYOUT
# =========================
buttons = [
    ['7','8','9','/','sin'],
    ['4','5','6','*','cos'],
    ['1','2','3','-','tan'],
    ['0','.','=','+','sqrt'],
    ['log','pi','C','(',')']
]

for row in buttons:
    row_frame = tk.Frame(frame, bg="black")
    row_frame.pack(expand=True, fill="both")

    for btn in row:
        if btn == "=":
            cmd = equal
        elif btn == "C":
            cmd = clear
        elif btn == "sin":
            cmd = sin_func
        elif btn == "cos":
            cmd = cos_func
        elif btn == "tan":
            cmd = tan_func
        elif btn == "sqrt":
            cmd = sqrt_func
        elif btn == "log":
            cmd = log_func
        elif btn == "pi":
            cmd = pi_func
        else:
            cmd = lambda x=btn: press(x)

        tk.Button(
            row_frame,
            text=btn,
            font=("Arial", 14),
            bg="#333333",
            fg="white",
            activebackground="#555555",
            command=cmd
        ).pack(side="left", expand=True, fill="both", padx=3, pady=3)

root.mainloop()
# =========================================
# ALL COLORS TURTLE GRAPHICS
# CENTER RAINBOW DESIGN
# 100% WORKING CODE
# =========================================

import turtle
import random

# =========================================
# SCREEN SETUP
# =========================================
screen = turtle.Screen()
screen.setup(900, 900)
screen.bgcolor("black")
screen.title("All Color Turtle Art 🌈")

# RGB MODE
screen.colormode(255)

# =========================================
# TURTLE SETUP
# =========================================
pen = turtle.Turtle()
pen.speed(0)
pen.width(3)

# =========================================
# ALL RGB COLORS
# =========================================
colors = [

    (255, 0, 0),       # Red
    (0, 255, 0),       # Green
    (0, 0, 255),       # Blue
    (255, 255, 0),     # Yellow
    (255, 0, 255),     # Pink
    (0, 255, 255),     # Cyan
    (255, 165, 0),     # Orange
    (128, 0, 128),     # Purple
    (255, 255, 255),   # White
    (128, 128, 128),   # Gray
    (0, 0, 0),         # Black
    (139, 69, 19),     # Brown
    (50, 205, 50),     # Lime
    (75, 0, 130),      # Indigo
    (255, 20, 147),    # Deep Pink
    (173, 216, 230),   # Light Blue
    (240, 230, 140),   # Khaki
    (0, 128, 128),     # Teal
    (220, 20, 60),     # Crimson
    (255, 215, 0)      # Gold
]

# =========================================
# CENTER POSITION
# =========================================
pen.penup()
pen.goto(0, 0)
pen.pendown()

# =========================================
# COLORFUL SPIRAL DESIGN
# =========================================
for i in range(300):

    # Random color
    pen.pencolor(random.choice(colors))

    pen.forward(i * 2)

    pen.right(91)

# =========================================
# CENTER TEXT
# =========================================
pen.penup()
pen.goto(0, -30)

pen.color("white")

pen.write(
    "All Colors Circle",
    align="CENTER",
    font=("Arial", 24, "bold")
)

# =========================================
# HIDE TURTLE
# =========================================
pen.hideturtle()

# =========================================
# FINISH
# =========================================
turtle.done()
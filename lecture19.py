# ==========================================================
# FULL VALENTINE CELEBRATION ❤️
# FULL HEART + BOY + GIRL
# USING ONLY RGB TUPLE COLORS
# ==========================================================

import turtle
import math

# ==========================================================
# SCREEN
# ==========================================================
screen = turtle.Screen()
screen.title("Valentine Day ❤️")
screen.bgcolor("black")
screen.setup(1000, 800)

# RGB MODE
screen.colormode(255)

# ==========================================================
# TURTLE
# ==========================================================
pen = turtle.Turtle()
pen.speed(0)
pen.pensize(3)
pen.hideturtle()

# ==========================================================
# COLORS USING TUPLES
# ==========================================================
RED = (255, 0, 0)
PINK = (255, 105, 180)
WHITE = (255, 255, 255)
YELLOW = (255, 255, 0)
BLUE = (0, 150, 255)
SKIN = (255, 220, 177)
PURPLE = (180, 0, 255)
BLACK = (0, 0, 0)

# ==========================================================
# FULL HEART FUNCTION
# ==========================================================
def draw_heart(x, y, size, color):

    pen.penup()
    pen.goto(x, y)
    pen.pendown()

    pen.color(color)
    pen.fillcolor(color)

    pen.begin_fill()

    for i in range(361):

        angle = math.radians(i)

        hx = 16 * (math.sin(angle) ** 3)
        hy = (
            13 * math.cos(angle)
            - 5 * math.cos(2 * angle)
            - 2 * math.cos(3 * angle)
            - math.cos(4 * angle)
        )

        pen.goto(
            x + hx * size,
            y + hy * size
        )

    pen.end_fill()

# ==========================================================
# DRAW BOY
# ==========================================================
def draw_boy(x, y):

    # Head
    pen.penup()
    pen.goto(x, y)
    pen.pendown()

    pen.color(SKIN)
    pen.fillcolor(SKIN)

    pen.begin_fill()
    pen.circle(35)
    pen.end_fill()

    # Eyes
    pen.penup()
    pen.goto(x - 12, y + 45)
    pen.dot(6, BLACK)

    pen.goto(x + 12, y + 45)
    pen.dot(6, BLACK)

    # Smile
    pen.goto(x - 10, y + 25)
    pen.setheading(-60)
    pen.pendown()
    pen.circle(12, 120)

    # Body
    pen.color(BLUE)
    pen.pensize(8)

    pen.penup()
    pen.goto(x, y)
    pen.pendown()
    pen.goto(x, y - 120)

    # Arms
    pen.penup()
    pen.goto(x, y - 40)
    pen.pendown()
    pen.goto(x - 60, y - 80)

    pen.penup()
    pen.goto(x, y - 40)
    pen.pendown()
    pen.goto(x + 60, y - 80)

    # Legs
    pen.penup()
    pen.goto(x, y - 120)
    pen.pendown()
    pen.goto(x - 40, y - 200)

    pen.penup()
    pen.goto(x, y - 120)
    pen.pendown()
    pen.goto(x + 40, y - 200)

# ==========================================================
# DRAW GIRL
# ==========================================================
def draw_girl(x, y):

    # Head
    pen.penup()
    pen.goto(x, y)
    pen.pendown()

    pen.color(SKIN)
    pen.fillcolor(SKIN)

    pen.begin_fill()
    pen.circle(35)
    pen.end_fill()

    # Eyes
    pen.penup()
    pen.goto(x - 12, y + 45)
    pen.dot(6, BLACK)

    pen.goto(x + 12, y + 45)
    pen.dot(6, BLACK)

    # Smile
    pen.goto(x - 10, y + 25)
    pen.setheading(-60)
    pen.pendown()
    pen.circle(12, 120)

    # Dress
    pen.penup()
    pen.goto(x, y)
    pen.pendown()

    pen.color(PINK)
    pen.fillcolor(PINK)

    pen.begin_fill()

    pen.goto(x - 60, y - 120)
    pen.goto(x + 60, y - 120)
    pen.goto(x, y)

    pen.end_fill()

    # Arms
    pen.penup()
    pen.goto(x, y - 30)
    pen.pendown()
    pen.goto(x - 60, y - 70)

    pen.penup()
    pen.goto(x, y - 30)
    pen.pendown()
    pen.goto(x + 60, y - 70)

    # Legs
    pen.penup()
    pen.goto(x - 20, y - 120)
    pen.pendown()
    pen.goto(x - 20, y - 200)

    pen.penup()
    pen.goto(x + 20, y - 120)
    pen.pendown()
    pen.goto(x + 20, y - 200)

# ==========================================================
# BACKGROUND STARS
# ==========================================================
star = turtle.Turtle()
star.speed(0)
star.hideturtle()
star.penup()

star_positions = [
    (-450, 300),
    (-350, 250),
    (-200, 350),
    (0, 320),
    (250, 300),
    (420, 250),
    (-400, -50),
    (380, -100)
]

for pos in star_positions:
    star.goto(pos)
    star.dot(12, YELLOW)

# ==========================================================
# DRAW BIG FULL HEART
# ==========================================================
draw_heart(0, 50, 15, RED)

# INNER HEART
draw_heart(0, 50, 10, PINK)

# ==========================================================
# DRAW BOY & GIRL
# ==========================================================
draw_boy(-260, 100)
draw_girl(260, 100)

# ==========================================================
# FLOATING HEARTS
# ==========================================================
mini_hearts = [
    (-150, 250),
    (-80, 320),
    (80, 320),
    (150, 250),
    (0, 370)
]

for h in mini_hearts:
    draw_heart(h[0], h[1], 2, PURPLE)

# ==========================================================
# TEXT
# ==========================================================
pen.penup()
pen.goto(0, -320)
pen.color(WHITE)

pen.write(
    "❤️ HAPPY VALENTINE DAY ❤️",
    align="center",
    font=("Arial", 30, "bold")
)

# ==========================================================
# FINISH
# ==========================================================
turtle.done()
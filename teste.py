import turtle
import math

screen = turtle.Screen()
screen.bgcolor("black")

# 1) J + A primeiro, com uma tartaruga só para ele
texto = turtle.Turtle()
texto.hideturtle()
texto.penup()
texto.speed(0)
texto.color("white")
texto.goto(0, -20)
texto.write("J + A", align="center", font=("Arial", 36, "bold"))

# 2) Depois o coração de "I love you"
t = turtle.Turtle()
t.hideturtle()
t.penup()
t.speed(10)
t.color("#ffb6c1")

for scale in range(11, 17):
    for i in range(120):
        angle = i * (math.pi * 2) / 120
        x = 16 * (math.sin(angle) ** 3) * scale
        y = (13 * math.cos(angle) - 5 * math.cos(2 * angle)
             - 2 * math.cos(3 * angle) - math.cos(4 * angle)) * scale
        t.goto(x, y)
        t.write("I love you", align="center", font=("Arial", 8, "bold"))

turtle.done()
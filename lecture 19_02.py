import turtle   

t = turtle.Turtle()

for i in range(4):
    t.forward(100)   # Move forward 100 units
    t.right(90)      # Turn right 90 degrees


turtle.done()


#=============color square================#
import turtle

t = turtle.Turtle()

t.color("green")
t.pensize(2)

for i in range(4):
    t.forward(100)
    t.right(90)

turtle.done()

#=============fill color================
import turtle

t = turtle.Turtle()
t.speed(3)
t.color("blue")
t.fillcolor("yellow")

t.begin_fill()
for i in range(4):
        t.forward(100)
        t.right(90)
t.end_fill()

t.hideturtle()
turtle.done()

#==========Star============#


import turtle

t = turtle.Turtle()


for i in range(5):
    t.forward(150)
    t.right(144)

turtle.done()

#=========Circle===============#

import turtle

t = turtle.Turtle()

t.circle(100)   # Draw circle with radius 100

turtle.done()

#======================Indian Flag====================
import turtle

screen = turtle.Screen()
screen.title("Indian Flag")

t = turtle.Turtle()
t.speed(5)

#  draw rectangle
def draw_rectangle(color):
    t.fillcolor(color)
    t.begin_fill()
    for i in range(2):
        t.forward(300)
        t.right(90)
        t.forward(60)
        t.right(90)
    t.end_fill()

# Draw Saffron strip
t.penup()
t.goto(-150, 90)
t.pendown()
draw_rectangle("orange")

# Draw White strip
t.penup()
t.goto(-150, 30)
t.pendown()
draw_rectangle("white")

# Draw Green strip
t.penup()
t.goto(-150, -30)
t.pendown()
draw_rectangle("green")

# Draw Ashoka Chakra
t.penup()
t.goto(0, -30)
t.setheading(0)
t.pendown()

t.color("blue")
t.circle(30)   # Outer circle

# Draw 24 spokes
for i in range(24):
    t.penup()
    t.goto(0, 0)
    t.setheading(i * 15)
    t.forward(30)
    t.pendown()
    t.goto(0, 0)

t.hideturtle()

turtle.done()

#==================================

import turtle
t = turtle.Turtle()
t.hideturtle()
for steps in range(100):
    for c in ('blue', 'red', 'green'):
        t.color(c)
        t.forward(steps)
        t.right(30)
import turtle

screen = turtle.Screen()
screen.bgcolor("black")

t = turtle.Turtle()
t.speed(0)
colors = ["cyan", "magenta", "yellow", "lime"]

for i in range(72):
    t.pencolor(colors[i % len(colors)])
    t.forward(120)
    t.right(144)
    t.right(5)

turtle.done()

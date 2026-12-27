import random
import turtle

screen = turtle.Screen()
screen.title("target")
screen.bgcolor("navy")
screen.setup(width=500, height=500)
screen.tracer(0)

player = turtle.Turtle()
player.shape("turtle")
player.color("lightgreen")
player.penup()
player.speed(0)

target = turtle.Turtle()
target.shape("circle")
target.color("gold")
target.penup()
target.goto(100, 100)


score = 0
pen = turtle.Turtle()
pen.color("white")
pen.penup()
pen.hideturtle()
pen.goto(0, 210)
pen.write("score:0", align="center", font=("Arial", 16, "bold"))

step = 20


def go_up():
    y = player.ycor() + step
    player.sety(min(y, 220))


def go_down():
    y = player.ycor() - step
    player.sety(max(y, -220))


def go_left():
    x = player.xcor() - step
    player.setx(max(x, -220))


def go_right():
    x = player.xcor() + step
    player.setx(min(x, 220))


screen.listen()
screen.onkey(go_up, "Up")
screen.onkey(go_down, "Down")
screen.onkey(go_left, "Left")
screen.onkey(go_right, "Right")

while True:
    screen.update()
    if player.distance(target) < 25:
        x = random.randint(-200, 200)
        y = random.randint(-200, 200)
        target.goto(x, y)
        score += 1
        pen.clear()
        pen.write(f"score: {score}", align="center", font=("Arial", 16, "bold"))

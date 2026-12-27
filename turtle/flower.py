import turtle


def draw_petal(pen: turtle.Turtle, radius: float = 100, angle: float = 60):
    pen.begin_fill()
    pen.circle(radius, angle)
    pen.left(180 - angle)
    pen.circle(radius, angle)
    pen.left(180 - angle)
    pen.end_fill()


def draw_stem(pen: turtle.Turtle, start_y: float = -8):
    pen.penup()
    pen.goto(0, start_y)
    pen.setheading(-82)
    pen.pendown()
    pen.color("darkgreen", "green")
    pen.pensize(5)

    stem_points: list[tuple[float, float]] = []
    for _ in range(24):
        pen.circle(260, 1.5)
        stem_points.append((pen.xcor(), pen.ycor()))

    return stem_points


def draw_leaf(
    pen: turtle.Turtle,
    x: float,
    y: float,
    heading: float,
    radius: float = 52,
    angle: float = 60,
):
    pen.penup()
    pen.goto(x, y)
    pen.setheading(heading)
    pen.pendown()

    pen.color("darkgreen", "green")
    pen.pensize(3)
    draw_petal(pen, radius=radius, angle=angle)


def main():
    screen = turtle.Screen()
    screen.bgcolor("white")

    pen = turtle.Turtle()
    pen.speed(4)
    pen.pensize(2)

    center_radius = 22

    # 1. Stem and leaves first (drawn behind the flower)
    stem_points = draw_stem(pen, start_y=-8)
    left_x, left_y = stem_points[10]
    right_x, right_y = stem_points[16]
    draw_leaf(pen, left_x, left_y, heading=155, radius=52, angle=60)
    draw_leaf(pen, right_x, right_y, heading=-25, radius=52, angle=60)

    # 2. Petals on top of the stem base
    petals = 6
    pen.color("darkred", "red")
    pen.pensize(2)
    pen.penup()
    pen.goto(0, 0)
    pen.setheading(0)
    pen.pendown()
    for _ in range(petals):
        draw_petal(pen, radius=100, angle=60)
        pen.left(360 / petals)

    # 3. Center on top of everything
    pen.penup()
    pen.goto(0, -center_radius)
    pen.setheading(0)
    pen.pendown()
    pen.color("orange", "gold")
    pen.begin_fill()
    pen.circle(center_radius)
    pen.end_fill()

    pen.hideturtle()
    turtle.done()


if __name__ == "__main__":
    main()

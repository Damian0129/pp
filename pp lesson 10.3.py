import turtle

turtle.hideturtle()
turtle.speed(5)

turtle.colormode(255)
r = 150
g = 0
b = 200
turtle.pencolor(r, g, b)

turtle.pensize(5)

turtle.penup()
turtle.goto(-100, 100)
turtle.pendown()

distanse = 200

for _ in range(4):
    turtle.forward(distanse)
    turtle.right(90)

turtle.penup()
turtle.goto(-80, 80)
turtle.pendown()

distanse = 40

for _ in range(4):
    turtle.forward(distanse)
    turtle.right(90)

turtle.penup()
turtle.goto(40, 80)
turtle.pendown()

for _ in range(4):
    turtle.forward(distanse)
    turtle.right(90)

turtle.penup()
turtle.goto(-80, -40)
turtle.pendown()

for i in range(4):
    if i % 2 == 0:
        distanse = 160
    else:
        distanse = 40

    turtle.forward(distanse)
    turtle.right(90)

turtle.done()

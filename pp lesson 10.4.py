import turtle

turtle.hideturtle()
turtle.speed(5)

turtle.colormode(255)

turtle.pensize(5)

for i in range(8):
    if i % 2 == 0:
        r = 255
        g = 0
        b = 0
        turtle.pencolor(r, g, b)
    else:
        r = 0
        g = 0
        b = 255
        turtle.pencolor(r, g, b)
    turtle.forward(110)
    turtle.left(45)

turtle.done()

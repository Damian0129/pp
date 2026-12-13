import turtle

turtle.hideturtle()

turtle.colormode(255)
r = 150
g = 0
b = 200
turtle.pencolor(r, g, b)

turtle.pensize(5)

for _ in range(4):
    turtle.forward(100)
    turtle.right(90)


turtle.done()

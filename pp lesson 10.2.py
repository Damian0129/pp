import turtle

turtle.hideturtle()
turtle.speed(10)

turtle.colormode(255)
r = 150
g = 0
b = 200
turtle.pencolor(r, g, b)

turtle.pensize(5)

distance = 10

for _ in range(1, 10+1):
    turtle.pendown()
    turtle.forward(distance)

    turtle.penup()
    turtle.forward(distance * 2)

turtle.done()
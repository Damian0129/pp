import turtle

turtle.hideturtle()
turtle.speed(10)

turtle.colormode(255)
r = 150
g = 0
b = 200
turtle.pencolor(r, g, b)

turtle.pensize(5)

turtle.right(90)
distance = 100

for i in range(1, 20 + 1):
    turtle.forward(distance)
    turtle.left(90)

    if i % 2 == 0:
        distance -= 10


turtle.done()

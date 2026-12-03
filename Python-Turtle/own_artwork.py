import turtle

flower = turtle.Turtle()
flower.shape("turtle")
flower.speed(0)

colors = ["red", "orange", "yellow", "green", "blue", "purple"]

for i in range(36):
    flower.color(colors[i % 6])
    flower.circle(100)
    flower.left(10)

# Draw the centre
flower.penup()
flower.goto(0, -10)
flower.pendown()
flower.color("gold")
flower.begin_fill()
flower.circle(10)




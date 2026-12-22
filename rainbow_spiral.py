import turtle
turtle.bgcolor("black")
pen = turtle.Turtle()
pen.speed(0)
colors = ["red", "orange", "yellow", "lime", "cyan", "violet"]
for i in range(180):
    pen.color(colors[i % 6])
    pen.forward(i * 2)
    pen.right(59)
turtle.done()

import turtle

# Create a turtle
t = turtle.Turtle()

# Set the drawing speed
t.speed(0)

# Draw the spiral
for i in range(100):
    t.forward(i * 2)
    t.right(90)

# Keep the window open
turtle.done()
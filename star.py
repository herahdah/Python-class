import turtle

# Create a turtle
t = turtle.Turtle()

# Set the drawing speed
t.speed(3)

# Draw the star
for i in range(5):
    t.forward(150)
    t.right(144)

# Keep the window open
turtle.done()
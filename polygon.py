import turtle

# Create a turtle screen
t = turtle.Turtle()

# Take input from the user
sides = int(input("Enter the number of sides: "))

# Calculate the turning angle
angle = 360 / sides

# Draw the polygon
for i in range(sides):
    t.forward(100)
    t.right(angle)

# Keep the window open
turtle.done()
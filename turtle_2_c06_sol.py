# LIBRARY IMPORTS
import turtle

# CONSTANTS
WIDTH = 400
HEIGHT = 300
LENGTH = 80

# MAIN
turtle.mode("logo")
screen = turtle.Screen()
screen.setup(WIDTH, HEIGHT)
pet = turtle.Turtle()

# a practice line, which then needs to be cleared
pet.forward(20)
pet.reset()


# draw the four points of the compass
for heading in range(0, 360, 90):
    if heading == 0:
        pet.pensize(6)
    else:
        pet.pensize(1)

    pet.setheading(heading)
    pet.forward(LENGTH)
    pet.back(LENGTH)

# finish off
pet.hideturtle()
turtle.done()

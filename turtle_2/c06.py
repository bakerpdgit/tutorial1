# LIBRARY IMPORTS
import turtle

# CONSTANTS
WIDTH = 400
HEIGHT = 300
LENGTH = 80

# MAIN
turtle.____(____)
screen = turtle.____()
screen.____(WIDTH, HEIGHT)
pet = turtle.Turtle()

# a practice line, which then needs to be cleared
pet.forward(20)
pet.____()


# draw the four points of the compass
for heading in range(0, 360, ____):
    if heading == 0:
        pet.pensize(____)
    else:
        pet.pensize(1)

    pet.setheading(____)
    pet.forward(LENGTH)
    pet.back(LENGTH)

# finish off
pet.hideturtle()
turtle.done()

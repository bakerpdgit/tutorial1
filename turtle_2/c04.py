# LIBRARY IMPORTS
import turtle
import random

# CONSTANTS
ARMS = 12
ARM_LENGTH = 60
COLOURS = ["red", "orange", "yellow", "green", "blue", "indigo", "violet"]

# GLOBAL VARIABLES
index = 0

# MAIN
pet = turtle.Turtle()
pet.speed(0)

for count in range(ARMS):
    pet.setheading(count * 360 / ARMS)
    pet.forward(ARM_LENGTH)

    # a filled circle on every other arm
    if count % 2 == 0:
        index = random.randint(0, len(COLOURS) - 1)
        pet.fillcolor(COLOURS[index])
        pet.begin_fill()
        pet.circle(10)
        pet.end_fill()

    pet.setposition(0, 0)

turtle.done()

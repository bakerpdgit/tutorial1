# LIBRARY IMPORTS
import turtle

# CONSTANTS
SIDES = 6
SIDE_LENGTH = 80

# MAIN
pet = turtle.Turtle()
pet.speed(3)
pet.pencolor("blue")
pet.pensize(4)

for count in range(SIDES):
    pet.forward(SIDE_LENGTH)
    pet.right(360 / SIDES)

turtle.done()

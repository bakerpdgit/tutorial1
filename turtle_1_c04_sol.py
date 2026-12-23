# LIBRARY IMPORTS
import turtle

# CONSTANTS
PEAKS = 4
LENGTH = 50

# MAIN
pet = turtle.Turtle()
pet.speed(0)
pet.pencolor("green")
pet.pensize(3)

for count in range(PEAKS):
    pet.left(60)
    pet.forward(LENGTH)
    pet.right(120)
    pet.forward(LENGTH)
    pet.left(60)

# finish off
pet.hideturtle()
turtle.done()

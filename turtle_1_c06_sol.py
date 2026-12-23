# LIBRARY IMPORTS
import turtle

# CONSTANTS
SIDE = 50
STARTS = [-100, 50]

# MAIN
pet = turtle.Turtle()
pet.hideturtle()

for x in STARTS:
    # move to the start of the next square
    pet.penup()
    pet.setposition(x, 0)
    pet.pendown()

    # draw the square
    pet.showturtle()
    pet.setheading(0)
    for count in range(4):
        pet.forward(SIDE)
        pet.left(90)

    pet.hideturtle()

# go back to the centre
pet.penup()
pet.home()
turtle.done()

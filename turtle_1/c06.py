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
    pet.____()
    pet.____(x, 0)
    pet.____()

    # draw the square
    pet.showturtle()
    pet.setheading(____)
    for count in range(____):
        pet.forward(SIDE)
        pet.left(90)

    pet.hideturtle()

# go back to the centre
pet.penup()
pet.____()
turtle.done()

# LIBRARY IMPORTS
import turtle

# CONSTANTS
WIDTH = 80
HEIGHT = 100

# MAIN
pet = turtle.Turtle()

pet.forward(WIDTH)
pet.back(WIDTH / 2)
pet.right(90)
pet.forward(HEIGHT)

# finish off
pet.hideturtle()
turtle.done()

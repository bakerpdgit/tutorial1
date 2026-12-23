# LIBRARY IMPORTS
import turtle
import time

# CONSTANTS
WIDTH = 400
HEIGHT = 300

# MAIN
turtle.mode("logo")
screen = turtle.Screen()
screen.setup(WIDTH, HEIGHT)
pet = turtle.Turtle()

# a red line going right, which will be cleared
pet.pencolor("red")
pet.setheading(90)
pet.forward(100)
time.sleep(1)
pet.reset()


# a black line going up
pet.forward(100)

turtle.done()

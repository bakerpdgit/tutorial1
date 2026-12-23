# LIBRARY IMPORTS
import turtle

# CONSTANTS
RADIUS = 60

# MAIN
pet = turtle.Turtle()
pet.pencolor("green")
pet.pensize(5)
pet.fillcolor("red")
pet.setheading(90)

pet.begin_fill()
pet.circle(RADIUS, 180)
pet.left(90)
pet.forward(RADIUS * 2)
pet.end_fill()

# finish off
pet.hideturtle()
turtle.done()

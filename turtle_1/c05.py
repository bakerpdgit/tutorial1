# LIBRARY IMPORTS
import turtle

# MAIN
pet = turtle.Turtle()

# a line straight up from the centre
pet.setheading(90)
pet.forward(80)


# move to the left without drawing
pet.hideturtle()
pet.penup()
pet.setposition(-100, 0)
pet.pendown()
pet.showturtle()


# a line straight down
pet.setheading(270)
pet.forward(80)


# go back to the centre, drawing a line, and face right
pet.home()
pet.setheading(0)

turtle.done()

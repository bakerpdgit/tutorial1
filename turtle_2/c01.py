# LIBRARY IMPORTS
import turtle

# MAIN
pet = turtle.Turtle()

# an orange circle
pet.fillcolor("orange")
pet.begin_fill()
pet.circle(40)
pet.end_fill()


# move to the left without drawing, and face down
pet.penup()
pet.setposition(-60, 0)
pet.setheading(270)
pet.pendown()


# half a circle for the bowl
pet.fillcolor("blue")
pet.begin_fill()
pet.circle(60, 180)
pet.end_fill()

turtle.done()

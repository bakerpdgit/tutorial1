# LIBRARY IMPORTS
import turtle

# SUBPROGRAMS
def draw_square(p_turtle, p_x, p_y, p_side, p_colour):
    # move to the start without drawing
    p_turtle.penup()
    p_turtle.setposition(p_x, p_y)
    p_turtle.pendown()

    # draw the filled square
    p_turtle.fillcolor(p_colour)
    p_turtle.begin_fill()
    for count in range(4):
        p_turtle.forward(p_side)
        p_turtle.left(90)

    p_turtle.end_fill()

# MAIN
pet = turtle.Turtle()
draw_square(pet, -100, 0, 60, "red")
draw_square(pet, -20, 0, 50, "cyan")
draw_square(pet, 60, 0, 40, "gold")

# finish off
pet.hideturtle()
turtle.done()

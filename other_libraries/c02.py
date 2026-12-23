# LIBRARY IMPORTS
import random

# CONSTANTS
COLOURS = ["red", "green", "blue", "yellow"]

# GLOBAL VARIABLES
again = True
roll = 0
index = 0

# MAIN
while again:
    roll = random.randint(1, 6)
    index = random.randint(0, len(COLOURS) - 1)
    print("I rolled a", COLOURS[index], "die and got", roll)
    again = input("again (y/n)? ").lower() == "y"

# LIBRARY IMPORTS
import random

# CONSTANTS
LAYOUT = "you rolled {} with a bonus of {:.2f}"

# GLOBAL VARIABLES
roll = 0
bonus = 0.0

# SUBPROGRAMS
def roll_die():
    return random.randint(1, 6)

def get_bonus():
    return random.random() * 2

# MAIN
roll = roll_die()
bonus = get_bonus()
print(LAYOUT.format(roll, bonus))

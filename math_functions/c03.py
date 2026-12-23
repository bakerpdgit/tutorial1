# LIBRARY IMPORTS
import math

# CONSTANTS
APPROXIMATION = 177 / 100
LAYOUT = "so the percentage error is {:.2f}%"

# GLOBAL VARIABLES
root = 0.0
error = 0.0

# MAIN
print("some people use this for the square root of pi:", APPROXIMATION)
root = math.sqrt(math.pi)
print("but a better approximation is", root)

error = (APPROXIMATION - root) / root * 100
print(LAYOUT.format(error))

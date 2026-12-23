# LIBRARY IMPORTS
import math

# CONSTANTS
LAYOUT = "perimeter: {:.2f}"

# GLOBAL VARIABLES
area = 0.0
side = 0.0
perimeter = 0.0

# MAIN
area = float(input("enter the area of the square: "))
side = math.sqrt(area)
perimeter = side * 4
print(LAYOUT.format(perimeter))

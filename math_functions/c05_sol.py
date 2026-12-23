# LIBRARY IMPORTS
import math

# CONSTANTS
COVERAGE = 10
LAYOUT = "area {:.1f} square metres, tins needed: {}"

# GLOBAL VARIABLES
radius = 0.0
area = 0.0
tins = 0

# MAIN
radius = float(input("enter the radius in metres: "))
area = math.pi * radius ** 2
tins = math.ceil(area / COVERAGE)
print(LAYOUT.format(area, tins))

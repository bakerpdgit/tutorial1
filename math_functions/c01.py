# LIBRARY IMPORTS
import math

# CONSTANTS
LAYOUT = "For number {}: ceiling is {}, floor is {}, 1dp round is {}"

# GLOBAL VARIABLES
nums = [2.81, 3.17, 7.14, -4.63, 1.08, -7.54, 6.0]

# MAIN
for num in nums:
    print(LAYOUT.format(num, math.ceil(num), math.floor(num), round(num, 1)))

# LIBRARY IMPORTS
import random

# CONSTANTS
CHANCE_OF_RAIN = 0.3
LAYOUT = "day {}: {:.1f} degrees, {}"

# GLOBAL VARIABLES
temperature = 0.0
weather = ""

# MAIN
for day in range(1, 8):
    temperature = random.random() * 10 + 15
    if random.random() < CHANCE_OF_RAIN:
        weather = "rain"
    else:
        weather = "dry"

    print(LAYOUT.format(day, temperature, weather))

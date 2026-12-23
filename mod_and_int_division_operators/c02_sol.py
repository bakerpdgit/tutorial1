# CONSTANTS
LBS_IN_STONE = 14
LAYOUT = "that weight is {} stone and {} lbs"

# GLOBAL VARIABLES
weight = 0
stone = 0
lbs = 0

# MAIN
weight = int(input("enter weight in lbs: "))
stone = weight // LBS_IN_STONE
lbs = weight % LBS_IN_STONE
print(LAYOUT.format(stone, lbs))

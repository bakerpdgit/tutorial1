# CONSTANTS
HEADING_LAYOUT = "{:<10} {:>8}"
ROW_LAYOUT = "{:<10s} {:>+8.1f}"

# GLOBAL VARIABLES
places = ["Leeds", "Bristol", "Cardiff"]
changes = [3.5, -0.8, 12.0]

# MAIN
print(HEADING_LAYOUT.format("Place", "Change"))
for index in range(len(places)):
    print(ROW_LAYOUT.format(places[index], changes[index]))

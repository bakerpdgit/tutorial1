# CONSTANTS
HEADING_LAYOUT = "{:<10} {:>4} {:>8}"
ROW_LAYOUT = "{:<10s} {:>4d} {:>+8.1f}"
TABLE_WIDTH = 24

# GLOBAL VARIABLES
cities = ["London", "Oslo", "Cairo"]
days = [31, 28, 30]
changes = [1.25, -3.5, 0.75]

# MAIN
print(HEADING_LAYOUT.format("City", "Days", "Change"))
print("=" * TABLE_WIDTH)
for index in range(len(cities)):
    print(ROW_LAYOUT.format(cities[index], days[index], changes[index]))

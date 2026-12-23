# CONSTANTS
MINS_IN_HOUR = 60
HEADING_LAYOUT = "{:<10} {:>5} {:>5}"
ROW_LAYOUT = "{:<10} {:>5d} {:>5d}"

# GLOBAL VARIABLES
films = ["Up", "Frozen", "Titanic"]
lengths = [96, 102, 194]
hours = 0
mins = 0

# MAIN
print(HEADING_LAYOUT.format("Film", "Hours", "Mins"))
print("=" * 22)

for index in range(len(films)):
    hours = lengths[index] // MINS_IN_HOUR
    mins = lengths[index] % MINS_IN_HOUR
    print(ROW_LAYOUT.format(films[index], hours, mins))

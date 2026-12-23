# CONSTANTS
DAYS = ["SUN", "MON", "TUE", "WED", "THU", "FRI", "SAT"]
LAYOUT = "The current day is now {}"

# GLOBAL VARIABLES
position = 3
to_add = 0

# MAIN
print(LAYOUT.format(DAYS[position]))
to_add = int(input("enter num. of days to add on or 0 to quit: "))
while to_add > 0:
    position = (position + to_add) % len(DAYS)
    print(LAYOUT.format(DAYS[position]))
    to_add = int(input("enter num. of days to add on or 0 to quit: "))

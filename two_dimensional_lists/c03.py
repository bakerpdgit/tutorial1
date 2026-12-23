# CONSTANTS
LAYOUT = "{:<8} {:>5}"

# GLOBAL VARIABLES
teams = ["Reds", "Blues", "Greens"]
goals = [[2, 0, 1, 3],
         [1, 1, 4, 0],
         [0, 2, 2, 5]]
total = 0

# MAIN
print(LAYOUT.format("Team", "Goals"))


for row in range(len(goals)):
    # add up all of the goals in this row
    total = 0
    for column in range(len(goals[row])):
        total = total + goals[row][column]

    print(LAYOUT.format(teams[row], total))

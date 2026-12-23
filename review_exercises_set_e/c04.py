# GLOBAL VARIABLES
sports = []
continuing = True
sport = ""
position = ""

# MAIN
while continuing:
    sport = input("enter a new sport you like or stop to finish: ")
    if sport.lower() == "stop":
        continuing = False
    else:
        position = input("enter a position to add it (1,2,3...) or enter end to add to the end: ")
        if position == "end":
            sports.ap____(____)
        else:
            sports.insert(int(____) - 1, ____)

print("your sports list is", sports)

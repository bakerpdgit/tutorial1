# GLOBAL VARIABLES
colours = []
best = ""
worst = ""
neutral = ""

# MAIN
best = input("enter your favourite colour: ")
colours.append(best)

worst = input("enter your worst colour: ")
colours.append(worst)

neutral = input("finally enter a colour which you don't mind: ")
colours.insert(1, neutral)

print("your ordered colours list is", colours)

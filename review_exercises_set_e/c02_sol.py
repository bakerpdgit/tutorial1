# CONSTANTS
LAYOUT = "after {} has had a go, the order will be {}"

# GLOBAL VARIABLES
line = ""
names = []
next_player = ""

# MAIN
line = input("enter a list of names e.g. Jenny,Phil,Mark with no spaces: ")
names = line.split(",")

# move the first player to the end
next_player = names[0]
del names[0]
names.append(next_player)

print(LAYOUT.format(next_player, names))

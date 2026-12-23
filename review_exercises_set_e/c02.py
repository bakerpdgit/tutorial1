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
next_player = names[____]
del names[____]
names.append(____)

print(LAYOUT.format(____, names))

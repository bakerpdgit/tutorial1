# CONSTANTS
NAME = 0
AGE = 1
HEIGHT = 2
MEMBER = 3

# GLOBAL VARIABLES
person = ["Lydia", 25, 1.68, True]

# MAIN
print("name:", person[NAME])
print("height:", person[HEIGHT])

# Lydia has a birthday
person[AGE] = person[AGE] + 1
print("new age:", person[AGE])

if person[MEMBER]:
    print("this person is a member")

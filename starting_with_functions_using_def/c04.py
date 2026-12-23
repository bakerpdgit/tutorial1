# CONSTANTS
LAYOUT = "I shall call you {}-{}"

# GLOBAL VARIABLES
name1 = ""
name2 = ""

# SUBPROGRAMS
def get_valid_name():
    # local variables
    name = ""

    name = input("enter any single name: ")
    while len(name) == 0:
        print("invalid, please try again...")
        name = input("enter any single name: ")

    r____ name

# MAIN
name1 = g____()
name2 = g____()
print(LAYOUT.format(name1, name2))

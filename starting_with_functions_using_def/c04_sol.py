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

    return name

# MAIN
name1 = get_valid_name()
name2 = get_valid_name()
print(LAYOUT.format(name1, name2))

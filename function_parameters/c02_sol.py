# CONSTANTS
FORMAL_LAYOUT = "Dear {}"
INFORMAL_LAYOUT = "Hiya {}"

# GLOBAL VARIABLES
first_name = ""
choice = ""
message = ""

# SUBPROGRAMS
def say_hello(p_type, p_name):
    # local variables
    greeting = "unknown greeting type"

    if p_type.lower() == "formal":
        greeting = FORMAL_LAYOUT.format(p_name)
    elif p_type.lower() == "informal":
        greeting = INFORMAL_LAYOUT.format(p_name)

    return greeting

# MAIN
first_name = input("enter your first name: ")
choice = input("enter your greeting type - formal or informal: ")
message = say_hello(choice, first_name)
print(message)

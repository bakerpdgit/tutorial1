# CONSTANTS
RIDE_COST = 4

# GLOBAL VARIABLES
tokens = 0
any_left = False

# MAIN
tokens = int(input("how many tokens do you have? "))
tokens = tokens - RIDE_COST
any_left = bool(tokens)
print("tokens left:", tokens)
print("any left:", any_left)

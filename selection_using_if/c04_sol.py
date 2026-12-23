# CONSTANTS
SECRET_PASSWORD = "apple"

# GLOBAL VARIABLES
user_guess = ""

# MAIN
user_guess = input("guess the password: ")
if user_guess == SECRET_PASSWORD:
    print("correct")
else:
    print("incorrect")

print("thanks for playing")

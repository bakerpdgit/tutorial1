# GLOBAL VARIABLES
valid = False
code = ""

# MAIN
while not valid:
    code = input("enter a single lowercase character: ")
    if (len(code) == 1) and code.isalpha() and code.islower():
        valid = True
    else:
        print("error, please try again...")

print("code accepted")

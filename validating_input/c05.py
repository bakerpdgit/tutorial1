# GLOBAL VARIABLES
code = ""

# MAIN
while True:
    code = input("enter the employee 3-letter uppercase code: ")
    if (len(code) == 3) and code.isalpha() and code.isupper():
        break
    print("error, please try again...")

print("code accepted")

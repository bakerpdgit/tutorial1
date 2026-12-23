# GLOBAL VARIABLES
valid = False
code = ""

# MAIN
while not valid:
    code = input("enter the two letter code in the format Aa (e.g. Nd): ")
    if (code.isalpha() and (len(code) == 2) and
            code[0].isupper() and code[1].islower()):
        valid = True
    else:
        print("try again...")

print("accepted")

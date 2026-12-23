# GLOBAL VARIABLES
choice = ""

# MAIN
choice = input("enter 1 for beep, 2 for bop or 3 for boop: ")
if choice == "1":
    print("beep")
elif choice == "2":
    print("bop")
elif choice == "3":
    print("boop")
else:
    print("choice not recognised")

print("goodbye")

# GLOBAL VARIABLES
valid = False
choice = ""
num = 0

# MAIN
while not valid:
    choice = input("enter a whole number 0-99: ")
    if (len(choice) <= 2) and choice.isdigit():
        # it is only digits, so converting it can't cause an error
        num = int(choice)
        valid = True

print("nice, I also like", num)

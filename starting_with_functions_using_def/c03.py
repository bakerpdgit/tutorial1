# GLOBAL VARIABLES
is_human = False

# SUBPROGRAMS
def check_user():
    # local variables
    num1 = 0
    num2 = 0
    passed = False

    print("enter two whole numbers which add to 10 to show that you are human!")
    num1 = int(input("number 1: "))
    num2 = int(input("number 2: "))
    if num1 + num2 == 10:
        passed = True

    return passed

# MAIN
is_human = check_user()
if is_human:
    print("you are human!")
else:
    print("maybe you are a bot!")

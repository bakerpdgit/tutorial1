# GLOBAL VARIABLES
num = 0
result = 0

# SUBPROGRAMS
def find_max_digit(p_num):
    # local variables
    largest = 0

    for digit in str(____):
        if int(digit) > largest:
            largest = int(____)

    return ____

# MAIN
num = int(input("enter a number with multiple digits: "))
result = find_max_digit(____)
print("the largest digit in your number is", result)

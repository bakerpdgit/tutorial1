# GLOBAL VARIABLES
num = 0
result = 0

# SUBPROGRAMS
def find_max_digit(p_num):
    # local variables
    largest = 0

    for digit in str(p_num):
        if int(digit) > largest:
            largest = int(digit)

    return largest

# MAIN
num = int(input("enter a number with multiple digits: "))
result = find_max_digit(num)
print("the largest digit in your number is", result)

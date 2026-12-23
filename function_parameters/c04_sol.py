# GLOBAL VARIABLES
current = 0

# SUBPROGRAMS
def get_sum_digits(p_num):
    # local variables
    total = 0

    # convert to a string so that we can loop over the digits
    for digit in str(p_num):
        total = total + int(digit)

    return total

# MAIN
current = int(input("enter start positive whole number: "))
while current >= 10:
    current = get_sum_digits(current)

print("final result:", current)

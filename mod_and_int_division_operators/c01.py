# CONSTANTS
WHOLE_LAYOUT = "The whole part of {} divided by {} is {}"
REMAINDER_LAYOUT = "...and the remainder is {}"

# GLOBAL VARIABLES
num1 = 14
num2 = 3
quotient = 0
remainder = 0

# MAIN
quotient = num1 // num2
remainder = num1 % num2
print(WHOLE_LAYOUT.format(num1, num2, quotient))
print(REMAINDER_LAYOUT.format(remainder))

# CONSTANTS
HEADER = "+----------+"
LAYOUT = "|{:>10.3f}|"

# GLOBAL VARIABLES
num1 = 0
num2 = 0
result = 0.0

# MAIN
num1 = int(input("enter whole number 1: "))
num2 = int(input("enter whole number 2: "))
result = num1 / num2
print(HEADER)
print(LAYOUT.format(result))
print(HEADER)

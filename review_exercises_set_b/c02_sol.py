# GLOBAL VARIABLES
num1 = 0
num2 = 0

# MAIN
num1 = int(input("whole number 1? "))
num2 = int(input("whole number 2? "))
if (num1 == num2 + 1) or (num2 == num1 + 1):
    print("consecutive")
else:
    print("not consecutive")

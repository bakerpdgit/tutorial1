# GLOBAL VARIABLES
num = 0

# MAIN
num = int(input("enter a positive whole number: "))
if num > 20:
    print("above twenty")
elif num > 10:
    print("above ten")
elif num > 0:
    print("positive")
else:
    print("positive only please")

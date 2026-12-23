# LIBRARY IMPORTS
import math

# GLOBAL VARIABLES
items = []
choice = ""
num = 0.0
total = 0

# MAIN
items = input("enter comma separated decimals: ").split(",")
choice = input("choose 1) ceil, 2) floor, 3) round 0dp: ")

for item in items:
    num = float(item)
    if choice == "1":
        total = total + math.ceil(num)
    elif choice == "2":
        total = total + math.floor(num)
    else:
        total = total + int(round(num, 0))

print(total)

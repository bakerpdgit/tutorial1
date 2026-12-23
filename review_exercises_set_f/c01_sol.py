# CONSTANTS
LAYOUT = "{}){}"

# GLOBAL VARIABLES
fruits = []
fruit = ""

# MAIN
fruits = input("enter fruits comma separated: ").split(",")

for index in range(len(fruits)):
    fruit = fruits[index]
    print(LAYOUT.format(index + 1, fruit.upper()))

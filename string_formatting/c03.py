# CONSTANTS
LAYOUT = "{} {} owes me £{:.2f} for lunch"

# GLOBAL VARIABLES
first_name = ""
surname = ""
price = 0.0

# MAIN
first_name = input("first name: ")
surname = input("surname: ")
price = float(input("price of lunch: "))
print(LAYOUT.format(first_name, surname, price))

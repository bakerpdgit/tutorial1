# CONSTANTS
HEADER = "+------------+------------+"
LAYOUT = "|{:^12}|{:^12}|"

# GLOBAL VARIABLES
first_name = ""
surname = ""

# MAIN
first_name = input("first name: ")
surname = input("surname: ")
print("have a badge...")
print(HEADER)
print(LAYOUT.format(first_name, surname))
print(HEADER)

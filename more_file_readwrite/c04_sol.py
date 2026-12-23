# CONSTANTS
PREFIX = "\n"

# GLOBAL VARIABLES
name = ""

# MAIN
file = open("names.txt", "a")
for count in range(3):
    name = input("enter a new name: ")
    file.write(PREFIX + name)

file.close()


# now let's check the contents
file = open("names.txt", "r")
for line in file:
    print(line.strip())

file.close()

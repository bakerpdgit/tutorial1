# GLOBAL VARIABLES
name = ""
prefix = ""

# MAIN
name = input("enter a name: ")


file = open("nameletters.txt", "w")
for letter in name:
    file.write(prefix + str(ord(letter)))
    prefix = "\n"

file.close()


# check what has been written
file = open("nameletters.txt", "r")
for line in file:
    print(line.strip())

file.close()

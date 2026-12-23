# GLOBAL VARIABLES
name = ""
prefix = ""

# MAIN
name = input("enter a name: ")


file = open("nameletters.txt", ____)
for letter in ____:
    file.write(prefix + str(o____(letter)))
    prefix = "____"

file.close()


# check what has been written
file = open("nameletters.txt", "r")
for line in file:
    print(line.strip())

file.close()

# GLOBAL VARIABLES
limit = 0
prefix = ""
total = 0

# MAIN
limit = int(input("how many square numbers would you like to save? "))


# write the square numbers to the file
file = open("squares.txt", "w")
for num in range(1, limit + 1):
    file.write(prefix + str(num ** 2))
    prefix = "\n"

file.close()


# read them back in and add them up
file = open("squares.txt", "r")
for line in file:
    total = total + int(line.strip())

file.close()


print("All saved, their total is", total)

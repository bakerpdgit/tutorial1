# GLOBAL VARIABLES
limit = 0
prefix = ""
total = 0

# MAIN
limit = int(input("how many square numbers would you like to save? "))


# write the square numbers to the file
file = open("squares.txt", ____)
for num in range(1, limit + 1):
    file.w____(prefix + str(num ** 2))
    prefix = "\n"

file.close()


# read them back in and add them up
file = open("squares.txt", ____)
for line in ____:
    total = total + int(____.strip())

file.c____()


print("All saved, their total is", ____)

# GLOBAL VARIABLES
lines = []
total = 0

# MAIN
file = open("nums.txt", "r")
lines = file.readlines()
file.close()

for line in lines:
    total = total + int(line)

print("adding the numbers in the file gives:", total)

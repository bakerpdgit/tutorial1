# GLOBAL VARIABLES
count = 0

# MAIN
file = open("chars.txt", "r")
for line in file:
    if line.strip().isdigit():
        count = count + 1

file.close()

print("count of lines containing only digits:", count)

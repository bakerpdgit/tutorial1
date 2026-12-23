# MAIN
print("Here are my friends from the file...")

file = open("friends.txt", "r")
for line in file:
    print(line.strip())

file.close()

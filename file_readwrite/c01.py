file = open("friends.txt", "r")

print("Here are my friends from the file...")

for line in file:
  print(line.strip())

file.close()

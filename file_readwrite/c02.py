file = open("myfriends.txt", "w")

print("enter the name of three friends...")

prefix = ""  # don't write a new line before the first line
for idx in range(3):
  file.write(prefix + input('enter your next name: '))
  prefix = "\n"

file.close()

print("all done...now let's check they are still there...")

file = open("myfriends.txt", "r")

for line in file:
  print(line.strip())

file.close()

# GLOBAL VARIABLES
prefix = ""
name = ""

# MAIN
print("enter the names of three friends...")

file = open("myfriends.txt", "w")
for count in range(3):
    name = input("enter your next name: ")
    file.write(prefix + name)
    prefix = "\n"

file.close()


print("all done...now let's check they are still there...")

file = open("myfriends.txt", "r")
for line in file:
    print(line.strip())

file.close()

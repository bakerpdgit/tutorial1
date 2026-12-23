# GLOBAL VARIABLES
word = ""
choice = ""
num = 0

# MAIN
word = input("enter a word: ")

while True:
    choice = input("enter a number 1, 2 or 3: ")
    if (choice == "1") or (choice == "2") or (choice == "3"):
        break

num = int(choice)
print(word[:num])

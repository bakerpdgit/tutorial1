# GLOBAL VARIABLES
animal = ""

# MAIN
animal = input("favourite animal? ")
if animal.upper() == "FISH":
    print("totally agree!")
else:
    print("each to their own, but I like fish")

if animal.islower():
    print("you didn't use any capital letters")

if not animal.isalnum():
    print("your answer has a space or a symbol in it")

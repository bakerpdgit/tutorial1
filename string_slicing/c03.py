# GLOBAL VARIABLES
word = ""

# MAIN
word = input("enter a single word with several characters: ")
print("chop chop chop...")

# take the first letter off until there are none left
while len(word) > 0:
    print(word)
    word = word[1:]

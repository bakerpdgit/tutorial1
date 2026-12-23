# CONSTANTS
LAYOUT = "you used {} at index {}"

# GLOBAL VARIABLES
word = ""
letter = ""
first = 0
second = 0

# MAIN
word = input("enter a word: ")
letter = input("enter a letter to find in your word: ")

if word.find(letter) == -1:
    print("you didn't use that letter!")
else:
    # we know that it is there, so index() is safe
    first = word.index(letter)
    print(LAYOUT.format(letter, first))

    second = word.find(letter, first + 1)
    if second != -1:
        print(LAYOUT.format(letter, second))

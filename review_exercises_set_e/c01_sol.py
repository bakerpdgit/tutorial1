# CONSTANTS
LAYOUT = "an anagram is {}{}{}{}{}"

# GLOBAL VARIABLES
word = ""
letters = []

# MAIN
word = input("enter a five letter word: ")
letters = list(word)
print(LAYOUT.format(letters[2], letters[4], letters[0], letters[3], letters[1]))

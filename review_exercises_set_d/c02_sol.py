# GLOBAL VARIABLES
word = ""
extract = ""

# MAIN
word = input("enter a single word with several characters: ")
extract = word[:3] + word[len(word) - 2:]
print(extract)

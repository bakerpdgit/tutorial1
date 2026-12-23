# GLOBAL VARIABLES
word = ""
phrase = ""
position = 0

# MAIN
word = input("enter a word: ")
phrase = input("enter a phrase: ")
position = phrase.find(word)
if position != -1:
    print("I found", word, "at index", position)
else:
    print("no I can't find", word, "in that phrase")

# CONSTANTS
VOWELS = "aeiou"

# GLOBAL VARIABLES
word = ""
letter = ""

# MAIN
word = input("enter a word in lower case e.g. rabbit: ")
print("vowels occur at index positions:")

for index in range(len(word)):
    letter = word[index]
    if VOWELS.find(letter) != -1:
        print(index)

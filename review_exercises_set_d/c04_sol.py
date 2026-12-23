# GLOBAL VARIABLES
word = ""
result = ""

# MAIN
word = input("enter a word with a mix of upper and lower case letters e.g. Rat: ")

for letter in word:
    if letter.islower():
        result = result + letter.upper()
    else:
        result = result + letter.lower()

print(result)

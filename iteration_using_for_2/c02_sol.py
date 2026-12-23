# GLOBAL VARIABLES
text = ""
result = ""

# MAIN
text = input("enter a mix of letters, digits and symbols: ")

# only add the characters that are letters to the result
for character in text:
    if character.isalpha():
        result = result + character

print(result)

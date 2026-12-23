# GLOBAL VARIABLES
word = ""
middle = 0
result = ""

# MAIN
word = input("enter a single word with an odd number of characters: ")
middle = len(word) // 2
result = word[middle - 1:middle + 2]
print("middle three letters are:")
print(result)

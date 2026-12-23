# CONSTANTS
MATCH = "and"

# GLOBAL VARIABLES
sentence = ""
first = 0
second = 0

# MAIN
sentence = input("enter a sentence containing and at least twice: ").lower()
first = sentence.index(MATCH)
second = sentence.find(MATCH, first + 1)
print("the second time and occurs is at index", second)

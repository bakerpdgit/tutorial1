# GLOBAL VARIABLES
word = ""
position = 0
result = ""

# MAIN
word = input("enter a single word with several characters: ")
position = int(input("enter a letter position from 0 onwards: "))
print("removing that letter...")
result = word[:position] + word[position + 1:]
print(result)

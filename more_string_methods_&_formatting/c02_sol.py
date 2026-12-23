# GLOBAL VARIABLES
word = ""
x_index = 0

# MAIN
word = input("enter a word: ")
x_index = word.find("x")

print("the next letter after your first x is")
if (x_index == -1) or (x_index == len(word) - 1):
    print("impossible")
else:
    print(word[x_index + 1])

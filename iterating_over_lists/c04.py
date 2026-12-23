# GLOBAL VARIABLES
letters = []
count = 0

# MAIN
letters = input("enter comma-separated letters: ").split(",")

for index in range(____(letters)):
    if letters[____] == "x":
        if index == len(letters) - 1:
            # this is the last letter, so nothing follows it
            count = count + ____
        elif letters[index + 1] != ____:
            count = count + 1

print(count)

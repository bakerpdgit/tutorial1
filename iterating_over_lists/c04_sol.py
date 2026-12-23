# GLOBAL VARIABLES
letters = []
count = 0

# MAIN
letters = input("enter comma-separated letters: ").split(",")

for index in range(len(letters)):
    if letters[index] == "x":
        if index == len(letters) - 1:
            # this is the last letter, so nothing follows it
            count = count + 1
        elif letters[index + 1] != "y":
            count = count + 1

print(count)

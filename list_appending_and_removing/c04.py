# GLOBAL VARIABLES
stationery = ["pencil", "protractor", "pen", "ruler", "scissors", "stapler"]
choice = ""
found = False
index = 0

# MAIN
print(stationery)
choice = input("enter an item to remove: ")

# search until it is found or there is nothing left to check
while (not found) and (index < len(____)):
    if stationery[____] == ____:
        del stationery[____]
        found = True
    index = index + 1

print("your final list is", stationery)

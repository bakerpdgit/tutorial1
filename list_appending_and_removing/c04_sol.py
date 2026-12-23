# GLOBAL VARIABLES
stationery = ["pencil", "protractor", "pen", "ruler", "scissors", "stapler"]
choice = ""
found = False
index = 0

# MAIN
print(stationery)
choice = input("enter an item to remove: ")

# search until it is found or there is nothing left to check
while (not found) and (index < len(stationery)):
    if stationery[index] == choice:
        del stationery[index]
        found = True
    index = index + 1

print("your final list is", stationery)

# CONSTANTS
LAYOUT = "{} is {} years old and lives in {}"

# GLOBAL VARIABLES
people = [["Lydia", 25, "Ipswich"],
          ["Max", 31, "Edinburgh"],
          ["Malita", 57, "Hull"],
          ["Terry", 45, "Bristol"]]
target = ""
found = False
index = 0

# MAIN
target = input("who are you looking for? ")


# linear search
while (not found) and (index < len(people)):
    if people[index][0] == target:
        found = True
    else:
        index = index + 1


if found:
    print(LAYOUT.format(people[index][0], people[index][1], people[index][2]))
else:
    print("sorry, that person isn't in the table")

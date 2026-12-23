# CONSTANTS
RECORD_LAYOUT = "{},{},{}"
FOUND_LAYOUT = "FOUND: after their next birthday they will be {}"

# GLOBAL VARIABLES
people = [["Lydia", 25, "Ipswich"],
          ["Max", 31, "Edinburgh"],
          ["Malita", 57, "Hull"],
          ["Terry", 45, "Bristol"]]
prefix = ""
target = ""
fields = []
found = False

# MAIN
# save the table
file = open("records.csv", "w")
for person in people:
    file.write(prefix + RECORD_LAYOUT.format(person[0], person[1], person[2]))
    prefix = "\n"

file.close()


target = input("enter name to search for: ").lower()


# search the file for that name
file = open("records.csv", "r")
for line in file:
    fields = line.strip().split(",")
    if fields[0].lower() == target:
        found = True
        print(FOUND_LAYOUT.format(int(fields[1]) + 1))

file.close()


if not found:
    print("NOT FOUND")

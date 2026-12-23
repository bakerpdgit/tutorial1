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
file = o____("records.csv", "w")
for person in people:
    ____.write(prefix + RECORD_LAYOUT.format(person[0], person[1], person[2]))
    prefix = "\n"

file.c____()


target = input("enter name to search for: ").lower()


# search the file for that name
file = o____("records.csv", "____")
for line in f____:
    fields = line.strip().split(",")
    if fields[0].lower() == target:
        found = ____
        print(FOUND_LAYOUT.format(int(fields[____]) + 1))

file.c____()


if not found:
    print("NOT FOUND")

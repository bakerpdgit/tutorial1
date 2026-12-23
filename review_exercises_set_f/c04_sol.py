# CONSTANTS
HEADER = "+------------------+"
LAYOUT = "|{:<18}|"

# GLOBAL VARIABLES
entry = ""
names = []

# MAIN
entry = input("enter comma separated names: ")
names = entry.strip(",").split(",")

print(HEADER)
for name in names:
    print(LAYOUT.format(name.upper()))
print(HEADER)

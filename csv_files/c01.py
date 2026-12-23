# CONSTANTS
LAYOUT = "{:<8} {:<8} {:>6.2f}"

# GLOBAL VARIABLES
header = ""
fields = []
athletes = []

# MAIN
file = open("athletes.csv", "r")
header = file.readline().strip()

# turn each line into a record
for line in file:
    fields = line.strip().split(",")
    fields[2] = float(fields[2])
    athletes.append(fields)

file.close()


print("the fields are", header)
for athlete in athletes:
    print(LAYOUT.format(athlete[0], athlete[1], athlete[2]))

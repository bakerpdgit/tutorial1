# CONSTANTS
HEADER = "name,seconds"
LINE_LAYOUT = "\n{},{:.2f}"

# GLOBAL VARIABLES
qualifying_time = 0.0
heading = ""
fields = []
seconds = 0.0
lines = [HEADER]

# MAIN
qualifying_time = float(input("enter the qualifying time in seconds: "))


# find the athletes who are fast enough
file = open("athletes.csv", ____)
heading = file.readline()
for line in file:
    fields = line.____().split(____)
    seconds = float(fields[____])
    if seconds ____ qualifying_time:
        lines.append(LINE_LAYOUT.format(____))

file.close()


# save their names and times
file = open("qualified.csv", ____)
file.____(lines)
file.close()

print("athletes who qualified:", len(lines) - 1)

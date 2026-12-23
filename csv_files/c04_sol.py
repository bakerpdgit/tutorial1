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
file = open("athletes.csv", "r")
heading = file.readline()
for line in file:
    fields = line.strip().split(",")
    seconds = float(fields[2])
    if seconds <= qualifying_time:
        lines.append(LINE_LAYOUT.format(fields[0], seconds))

file.close()


# save their names and times
file = open("qualified.csv", "w")
file.writelines(lines)
file.close()

print("athletes who qualified:", len(lines) - 1)

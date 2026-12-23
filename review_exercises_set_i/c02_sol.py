# CONSTANTS
WETTEST_LAYOUT = "wettest month: {} with {:.1f} mm"
AVERAGE_LAYOUT = "average: {:.1f} mm"

# GLOBAL VARIABLES
header = ""
fields = []
rainfall = []
total = 0.0
wettest = 0

# MAIN
# read the file into a table
file = open("rainfall.csv", "r")
header = file.readline()
for line in file:
    fields = line.strip().split(",")
    fields[1] = float(fields[1])
    rainfall.append(fields)

file.close()


# wettest is the index of the wettest month found so far
for index in range(len(rainfall)):
    total = total + rainfall[index][1]
    if rainfall[index][1] > rainfall[wettest][1]:
        wettest = index


print(WETTEST_LAYOUT.format(rainfall[wettest][0], rainfall[wettest][1]))
print(AVERAGE_LAYOUT.format(total / len(rainfall)))

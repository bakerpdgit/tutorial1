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
header = file.____()
for line in file:
    fields = line.strip().split(",")
    fields[1] = ____(fields[1])
    rainfall.____(fields)

file.close()


# wettest is the index of the wettest month found so far
for index in range(len(rainfall)):
    total = total + rainfall[index][____]
    if rainfall[index][1] > rainfall[____][1]:
        wettest = ____


print(WETTEST_LAYOUT.format(rainfall[wettest][____], rainfall[wettest][1]))
print(AVERAGE_LAYOUT.format(____))

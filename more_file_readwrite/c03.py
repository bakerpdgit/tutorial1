# CONSTANTS
LINE_LAYOUT = "{},{}"

# GLOBAL VARIABLES
results = [["Jasmine", 37], ["Mark", 26], ["Antoin", 51]]
prefix = ""
name = ""
score = 0

# MAIN
file = open("scores.txt", "w")
for result in results:
    file.write(prefix + LINE_LAYOUT.format(result[0], result[1]))
    prefix = "\n"

file.close()


# now add one more name and score
name = input("new name: ")
score = int(input("new score: "))
file = open("scores.txt", "a")
file.write(prefix + LINE_LAYOUT.format(name, score))
file.close()


# check that they are all there
file = open("scores.txt", "r")
for line in file:
    print(line.strip())

file.close()

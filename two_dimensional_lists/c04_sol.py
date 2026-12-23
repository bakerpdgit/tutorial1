# GLOBAL VARIABLES
marks = [[62, 71, 58, 80],
         [45, 52, 70, 66],
         [90, 85, 69, 41]]
target = 0
count = 0

# MAIN
target = int(input("enter the target mark: "))

for row in range(len(marks)):
    for column in range(len(marks[row])):
        if marks[row][column] >= target:
            count = count + 1

print("marks at or above target:", count)

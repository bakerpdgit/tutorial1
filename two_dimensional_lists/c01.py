# GLOBAL VARIABLES
temps = [[14, 15, 13, 17, 18],
         [19, 21, 20, 16, 15],
         [12, 11, 14, 15, 17]]

# MAIN
print("all of the second week:", temps[1])
print("Wednesday of the second week:", temps[1][2])
print("weeks:", len(temps))
print("days in each week:", len(temps[0]))

# change one value
temps[0][3] = 16
print("the first week is now", temps[0])

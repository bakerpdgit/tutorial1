# CONSTANTS
HEADER = "+----------+----------+"
LAYOUT = "|{:^10}|{:^10}|"

# GLOBAL VARIABLES
furniture = ["table", "chair", "bookcase", "cabinet"]
weights = [18.8, 8.2, 14.3, 32.1]
min_weight = 0.0

# MAIN
min_weight = float(input("enter a min weight to filter: "))


# headings
print(HEADER)
print(LAYOUT.format("ITEM", "WEIGHT"))
print(HEADER)


# one row for each item that is heavy enough
for index in range(len(furniture)):
    if weights[index] >= min_weight:
        print(LAYOUT.format(furniture[index], weights[index]))

# GLOBAL VARIABLES
size = 0
table = []

# SUBPROGRAMS
def make_table(p_size):
    # local variables
    result = []
    line = []

    for row in range(1, p_size + 1):
        line = []
        for column in range(1, p_size + 1):
            line.append(____)
        result.append(____)

    return ____

# MAIN
size = int(input("what size of table? "))
table = ____
print(table)
print("the bottom right value is", table[____][____])

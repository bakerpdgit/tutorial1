# GLOBAL VARIABLES
total = 5

# SUBPROGRAMS
def show_double(p_num):
    # local variables
    double = 0
    total = 0

    double = p_num * 2
    total = double + 1
    print("inside the procedure, total is", total)

# MAIN
print("at the start, total is", total)
show_double(100)
print("at the end, total is still", total)

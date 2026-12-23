# GLOBAL VARIABLES
current = 0
repeats = 0

# SUBPROGRAMS
def double_me(p_num):
    return p_num * 2

# MAIN
current = int(input("starting whole number: "))
repeats = int(input("double how many times: "))
for count in range(repeats):
    current = double_me(current)

print("result:", current)

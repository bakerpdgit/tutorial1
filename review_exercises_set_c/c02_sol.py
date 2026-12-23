# GLOBAL VARIABLES
previous = 1
current = 1
next_term = 0

# MAIN
print(previous)
while current < 50:
    print(current)
    next_term = previous + current
    previous = current
    current = next_term

# LIBRARY IMPORTS
import time

# CONSTANTS
PAUSE = 0.1

# GLOBAL VARIABLES
start = 0

# MAIN
start = int(input("count down from? "))
for count in range(start, 0, -1):
    print(count)
    time.sleep(PAUSE)

print("lift off!")

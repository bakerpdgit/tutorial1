# LIBRARY IMPORTS
import time

# GLOBAL VARIABLES
limit = 0

# MAIN
limit = int(input("enter a number for me to count up to: "))
print("ok, here I go!")
for count in range(1, limit + 1):
    time.sleep(1)
    print(count)

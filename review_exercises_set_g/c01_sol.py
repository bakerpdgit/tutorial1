# CONSTANTS
LAYOUT = "{} {}"

# GLOBAL VARIABLES
start = 0
end = 0

# MAIN
start = int(input("enter start ASCII code number e.g. 65: "))
end = int(input("enter end ASCII code number e.g. 95: "))
for code in range(start, end + 1):
    print(LAYOUT.format(code, chr(code)))

# GLOBAL VARIABLES
letter = ""
code = 0

# MAIN
letter = input("enter a single letter to encode: ").upper()
code = ord(letter) + 1

# wrap around from Z to A
if code > ord("Z"):
    code = code - 26

print("your encoded character is:", chr(code))

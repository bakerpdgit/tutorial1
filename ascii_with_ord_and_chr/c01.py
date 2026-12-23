# GLOBAL VARIABLES
char1 = "A"
char2 = "a"
char3 = "&"
next_code = 0
next_char = ""

# MAIN
print(char1, "has code", ord(char1))
print(char2, "has code", ord(char2))
print(char3, "has code", ord(char3))

next_code = ord(char1) + 1
next_char = chr(next_code)
print(next_char, "is next in ASCII after", char1)

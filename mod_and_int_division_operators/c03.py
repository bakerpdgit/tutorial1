# CONSTANTS
ALPHABET_SIZE = 26

# GLOBAL VARIABLES
letter = ""
position = 0
places = 0

# MAIN
letter = input("enter an upper case letter: ")
places = int(input("number of places to add on? "))

# change to a position from 0 to 25, add on and wrap around
position = ord(letter) - ord("A")
position = (position + places) % ALPHABET_SIZE

print(chr(position + ord("A")))

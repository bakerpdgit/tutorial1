# GLOBAL VARIABLES
places = 0
message = ""
result = ""

# SUBPROGRAMS
def encode_letter(p_letter, p_places):
    # local variables
    code = 0

    code = ord(p_letter.upper()) + p_places
    if code > ord("Z"):
        code = code - 26

    return chr(code)

# MAIN
places = int(input("rotate right by how many characters 1-25? "))
message = input("enter message: ").replace(" ", "")

# build up the encoded message one letter at a time
for letter in message:
    result = result + encode_letter(letter, places)

print(result)

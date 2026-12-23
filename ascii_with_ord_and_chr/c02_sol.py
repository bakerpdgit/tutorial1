# GLOBAL VARIABLES
letter = ""
code = 0
lower_letter = ""

# MAIN
letter = input("enter a single upper-case character: ")
code = ord(letter)
lower_letter = chr(code + 32)
print("using my ASCII machine I have crunched it into the letter:", lower_letter)

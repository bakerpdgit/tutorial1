# CONSTANTS
LAYOUT = "{}{}{}"

# GLOBAL VARIABLES
tassel = ""
body = ""

# MAIN
tassel = input("enter tassel character e.g. ~ : ")
body = input("enter body character e.g. # : ")

# top tassels
for count in range(2):
    print(LAYOUT.format(____))

# main part of the scarf
for count in range(8):
    print(____.format(body, body, body))

# bottom tassels
for count in range(____):
    print(LAYOUT.____(tassel, tassel, tassel))

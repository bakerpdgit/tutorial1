# CONSTANTS
TITLE = 0
LENGTH = 1
PRICE = 2
LAYOUT = "{} lasts {} minutes and costs £{:.2f}"

# GLOBAL VARIABLES
film = ["Paddington", 95, 6.0]

# MAIN
film[PRICE] = float(input("enter the new price: "))
print(LAYOUT.format(film[TITLE], film[LENGTH], film[PRICE]))

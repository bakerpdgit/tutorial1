# CONSTANTS
FILENAME = "stock.csv"
LAYOUT = "{} {}"

# GLOBAL VARIABLES
stock = []
limit = 0

# SUBPROGRAMS
def read_stock(p_filename):
    # local variables
    header = ""
    fields = []
    table = []

    file = open(p_filename, "r")

    # read the header line, which isn't a record
    header = file.readline()

    for line in file:
        fields = line.strip().split(",")
        fields[1] = int(fields[1])
        fields[2] = float(fields[2])
        table.append(fields)

    file.close()
    return table

# MAIN
stock = read_stock(FILENAME)
limit = int(input("show products with fewer than how many? "))

for product in stock:
    if product[1] < limit:
        print(LAYOUT.format(product[0], product[1]))

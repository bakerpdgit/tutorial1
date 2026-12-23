# CONSTANTS
IN_FILE = "stock.csv"
OUT_FILE = "sale.csv"
LINE_LAYOUT = "{},{},{:.2f}"
DISCOUNT = 0.2

# GLOBAL VARIABLES
stock = []

# SUBPROGRAMS
def read_stock(p_filename):
    # local variables
    header = ""
    fields = []
    table = []

    file = open(p_filename, "r")
    header = file.readline()
    for line in file:
        fields = line.strip().split(",")
        fields[1] = int(fields[1])
        fields[2] = float(fields[2])
        table.append(fields)

    file.close()
    return table

def reduce_prices(p_table, p_discount):
    for index in range(len(p_table)):
        p_table[index][2] = p_table[index][2] * (1 - p_discount)

    return p_table

def write_stock(p_filename, p_table):
    file = open(p_filename, "w")
    file.write("product,quantity,price")
    for record in p_table:
        file.write("\n" + LINE_LAYOUT.format(record[0], record[1], record[2]))

    file.close()

# MAIN
stock = read_stock(IN_FILE)
stock = reduce_prices(stock, DISCOUNT)
write_stock(OUT_FILE, stock)


# check what has been written
file = open(OUT_FILE, "r")
for line in file:
    print(line.strip())

file.close()

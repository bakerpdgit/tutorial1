# CONSTANTS
HEADING_LAYOUT = "{:<10} {:>6} {:>7}"
ROW_LAYOUT = "{:<10} {:>6d} {:>7.2f}"
TOTAL_LAYOUT = "Total value: {:.2f}"

# GLOBAL VARIABLES
products = [["Pen", 120, 0.45],
            ["Notebook", 35, 2.5],
            ["Calculator", 8, 11.99]]
total = 0.0

# MAIN
print(HEADING_LAYOUT.format("Product", "Stock", "Price"))


for product in products:
    print(ROW_LAYOUT.format(product[0], product[1], product[2]))
    total = total + product[1] * product[2]


print(TOTAL_LAYOUT.format(total))

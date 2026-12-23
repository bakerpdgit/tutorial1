# CONSTANTS
BUY = 96
SELL = 128
LAYOUT = "Converting {} British pounds will give {} Indian rupees " + \
    "but converting {} rupees back at the end of the holiday " + \
    "would only give {} pounds because we have different BUY/SELL rates"

# GLOBAL VARIABLES
pounds = 0
rupees = 0
pounds_back = 0

# MAIN
pounds = int(input("enter number of pounds to convert: "))
rupees = pounds * BUY
pounds_back = rupees // SELL
print(LAYOUT.format(pounds, rupees, rupees, pounds_back))

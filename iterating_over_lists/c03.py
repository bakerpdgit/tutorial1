# CONSTANTS
FIRST_YEAR = 2018
LAYOUT = "in the tax year starting April {} the personal allowance was £{}"

# GLOBAL VARIABLES
allowances = [11850, 12500, 12500, 12570]

# MAIN
for index in range(len(allowances)):
    print(LAYOUT.format(FIRST_YEAR + index, allowances[index]))

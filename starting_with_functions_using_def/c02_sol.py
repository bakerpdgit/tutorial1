# CONSTANTS
LAYOUT = "|{:^12}|"

# SUBPROGRAMS
def terminator():
    print("+------------+")

def report_divider():
    print("+~~~~~~~~~~~~+")

# MAIN
terminator()
print(LAYOUT.format("Jane"))
report_divider()
print(LAYOUT.format("Craig"))
report_divider()
print(LAYOUT.format("Margaret"))
report_divider()
print(LAYOUT.format("Jonathan"))
terminator()

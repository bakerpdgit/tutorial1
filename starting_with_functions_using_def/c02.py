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
# call the report_divider procedure here
print(LAYOUT.format("Margaret"))
# call the report_divider procedure here
print(LAYOUT.format("Jonathan"))
terminator()

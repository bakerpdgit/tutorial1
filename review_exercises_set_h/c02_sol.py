# CONSTANTS
MONTHS = ["JAN", "FEB", "MAR", "APR", "MAY", "JUN",
          "JUL", "AUG", "SEP", "OCT", "NOV", "DEC"]

# GLOBAL VARIABLES
to_add = 0
position = 0

# SUBPROGRAMS
def add_months(p_position, p_to_add):
    # local variables
    new_position = 0

    new_position = (p_position + p_to_add) % len(MONTHS)
    return new_position

# MAIN
to_add = int(input("starting from JAN, jump how many months? "))
position = add_months(position, to_add)
print("the new month is:", MONTHS[position])

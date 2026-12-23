# CONSTANTS
FINE = 1.5
LAYOUT = "late books: {}, total fine: £{:.2f}"
DAYS_LEFT = 2

# GLOBAL VARIABLES
books = [["Dracula", "Stoker", 4],
         ["Emma", "Austen", -2],
         ["Dune", "Herbert", 0],
         ["Holes", "Sachar", -11]]
extra = 0
late = 0

# SUBPROGRAMS
def count_late(p_books, p_days_passed):
    # local variables
    count = 0

    for book in p_books:
        if book[DAYS_LEFT] - p_days_passed < 0:
            count = count + 1

    return count

# MAIN
extra = int(input("how many days have passed since the list was made? "))
late = count_late(books, extra)
print(LAYOUT.format(late, late * FINE))

# CONSTANTS
LAYOUT = "the trip will cost £{}"

# GLOBAL VARIABLES
students = 0
ticket = 0
coach = 0
cost = 0

# SUBPROGRAMS
def get_trip_cost(p_students, p_ticket, p_coach):
    # local variables
    result = 0

    result = p_students * p_ticket + p_coach
    return result

# MAIN
students = int(input("how many students? "))
ticket = int(input("ticket price in whole pounds? "))
coach = int(input("coach price in whole pounds? "))
cost = get_trip_cost(students, ticket, coach)
print(LAYOUT.format(cost))

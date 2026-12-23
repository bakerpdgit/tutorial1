# GLOBAL VARIABLES
day = ""

# MAIN
day = input("enter a day of the week e.g. Monday: ").lower()
if day == "monday":
    print("tomorrow is Tuesday")
elif day == "tuesday":
    print("tomorrow is Wednesday")
elif day == "wednesday":
    print("tomorrow is Thursday")
elif day == "thursday":
    print("tomorrow is Friday")
elif day == "friday":
    print("tomorrow is Saturday")
elif day == "saturday":
    print("tomorrow is Sunday")
elif day == "sunday":
    print("tomorrow is Monday")
else:
    print("I don't know that day")

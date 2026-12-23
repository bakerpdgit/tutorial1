# GLOBAL VARIABLES
age = 0
is_member = False

# MAIN
age = int(input("how old are you? "))
is_member = input("are you a member (y/n)? ") == "y"

if (age < 5) or ((age > 64) and is_member):
    print("free entry")
else:
    # everybody here pays, but how much?
    if not is_member:
        print("full price")
    else:
        print("member price")

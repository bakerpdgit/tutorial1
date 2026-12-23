# CONSTANTS
PASS_MARK = 40

# GLOBAL VARIABLES
name = ""
score = 0
has_name = False
has_passed = False

# MAIN
name = input("enter your name: ")
score = int(input("enter your score: "))
has_name = bool(name)
has_passed = score >= PASS_MARK
print("name entered:", has_name)
print("passed:", has_passed)

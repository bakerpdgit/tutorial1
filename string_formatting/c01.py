# CONSTANTS
LENGTH_LAYOUT = "you entered {} which has {} characters in it"
NEXT_LAYOUT = "can you find a subject with {} characters?"

# GLOBAL VARIABLES
subject = ""

# MAIN
subject = input("enter your favourite school subject: ")
print(LENGTH_LAYOUT.format(subject, len(subject)))
print(NEXT_LAYOUT.format(len(subject) + 1))

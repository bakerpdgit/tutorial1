# GLOBAL VARIABLES
animals = []
initials = ""

# SUBPROGRAMS
def get_initials(p_words):
    # local variables
    first_char = ""
    result = ""

    for word in p_words:
        first_char = word[____]
        result = result + ____

    return ____

# MAIN
animals = input("enter some comma separated animals e.g. dog,cat,frog: ").split(",")
initials = get_initials(animals)
print("tell someone the initials:", ____)
print("...and see if they can guess your animals!")

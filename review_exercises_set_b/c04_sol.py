# GLOBAL VARIABLES
phrase = ""

# MAIN
phrase = input("enter a phrase that contains every vowel at least once: ").upper()

# every one of the vowels must be found
if ((phrase.find("A") != -1) and
        (phrase.find("E") != -1) and
        (phrase.find("I") != -1) and
        (phrase.find("O") != -1) and
        (phrase.find("U") != -1)):
    print("right")
else:
    print("wrong")

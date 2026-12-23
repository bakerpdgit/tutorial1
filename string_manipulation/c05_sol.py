# GLOBAL VARIABLES
phrase = ""

# MAIN
phrase = input("tell me a fact about an animal you like: ").upper()
if "DOG" in phrase:
    print("I like to hear dog facts")
elif "CAT" in phrase:
    print("I like to hear cat facts")
elif "ELEPHANT" in phrase:
    print("I like to hear elephant facts")
elif "ZEBRA" in phrase:
    print("I like to hear zebra facts")

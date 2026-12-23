# GLOBAL VARIABLES
choices = ""
animals = []
first_choice = ""

# MAIN
choices = input("enter your 3 favourite animals separated by commas e.g. cat,fish,dog: ")
animals = choices.split(",")
first_choice = animals[0]
print("your first choice was", first_choice)

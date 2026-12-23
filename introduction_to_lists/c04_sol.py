# GLOBAL VARIABLES
choices = ""
names = []

# MAIN
choices = input("enter some names separated by commas, as many as you want: ")
names = choices.split(",")
names[-1] = "Eddie"
print("I've made a small change...")
print(names)

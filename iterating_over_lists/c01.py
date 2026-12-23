# CONSTANTS
LAYOUT = "...{}s"

# GLOBAL VARIABLES
rainy_kit = ["hat", "coat", "umbrella", "cagoule"]

# MAIN
print("it is raining, please can you all get your")
for word in rainy_kit:
    print(LAYOUT.format(word))

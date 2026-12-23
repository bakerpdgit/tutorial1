# GLOBAL VARIABLES
title = "***cats_and_dogs***"
tidy_title = ""

# MAIN
tidy_title = title.strip("*")
print(tidy_title)
tidy_title = tidy_title.replace("_", " ")
print(tidy_title)
print("the original is still", title)

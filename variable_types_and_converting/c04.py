# GLOBAL VARIABLES
text1 = ""
text2 = ""
joined = ""
total = 0

# MAIN
text1 = input("decimal 1? ")
text2 = input("decimal 2? ")
joined = text1 + text2
print("adding before converting gives", joined)
total = int(text1) + int(text2)
print("adding after converting gives", total)

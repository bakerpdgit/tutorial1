# CONSTANTS
LAYOUT = "Hi {}"

# GLOBAL VARIABLES
names = []

# SUBPROGRAMS
def say_greeting(p_name):
    print(LAYOUT.format(p_name))

# MAIN
for count in range(3):
    names.append(input("next name: "))

for name in names:
    say_greeting(name)

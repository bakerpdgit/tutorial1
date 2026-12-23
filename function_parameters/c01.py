# CONSTANTS
LAYOUT = "jumping {}"

# SUBPROGRAMS
def do_jump(p_times, p_where):
    for count in range(p_times):
        print(LAYOUT.format(p_where))

# MAIN
do_jump(3, "in the puddle")
print("like we're in a muddle")

do_jump(2, "in the pond")
print("like a new James Bond")

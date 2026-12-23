# GLOBAL VARIABLES
num = 1
stopping = False
choice = ""

# MAIN
while not stopping:
    print("hell" + "o" * num)
    choice = input("enter stop to exit or anything else to continue: ")
    if choice == "stop":
        stopping = True
    num = num + 1

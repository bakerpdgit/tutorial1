# GLOBAL VARIABLES
furniture = ["chair", "bed", "sofa", "cupboard"]
rejected = list()

# MAIN
# move the sofa (index 2) to the rejected list
rejected.append(furniture[2])
del furniture[2]

print("too expensive:", rejected)
print("so we'll just take the following:", furniture)

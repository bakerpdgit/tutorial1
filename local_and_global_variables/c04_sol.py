# GLOBAL VARIABLES
temperature = 0

# SUBPROGRAMS
def limit_temperature(p_temperature):
    # local variables
    result = 0

    # keep the temperature between 5 and 30
    if p_temperature < 5:
        result = 5
    elif p_temperature > 30:
        result = 30
    else:
        result = p_temperature

    return result

# MAIN
temperature = int(input("set the temperature: "))
temperature = limit_temperature(temperature)
print("the heating is set to", temperature)

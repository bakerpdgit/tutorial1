# CONSTANTS
SCORE_LAYOUT = "your score is now {}"

# GLOBAL VARIABLES
score = 0
guess = ""

# SUBPROGRAMS
def update_score(p_score, p_is_right):
    # local variables
    new_score = 0
    points = -1

    if p_is_right:
        points = 3

    new_score = p_score + points
    return new_score

# MAIN
guess = input("what is the capital of France? ")
score = update_score(score, guess.lower() == "paris")
print(SCORE_LAYOUT.format(score))


guess = input("what is the capital of Italy? ")
score = update_score(score, guess.lower() == "rome")
print(SCORE_LAYOUT.format(score))

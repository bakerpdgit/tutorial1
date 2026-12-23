# GLOBAL VARIABLES
board = [["O", "-", "-"],
         ["-", "X", "-"],
         ["-", "-", "O"]]
row = 0
column = 0

# MAIN
row = int(input("which row (0-2)? "))
column = int(input("which column (0-2)? "))

if board[row][column] == "-":
    board[row][column] = "X"
else:
    print("that square is taken")

for line in board:
    print(line)

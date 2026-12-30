# 12. Tic Tac Toe game (two players)
WINS = [(0, 1, 2), (3, 4, 5), (6, 7, 8),
        (0, 3, 6), (1, 4, 7), (2, 5, 8),
        (0, 4, 8), (2, 4, 6)]


def show(board):
    print()
    for i in range(0, 9, 3):
        print(" " + " | ".join(board[i:i + 3]))
        if i < 6:
            print("---+---+---")
    print()


def has_won(board, player):
    return any(all(board[i] == player for i in line) for line in WINS)


board = [str(i) for i in range(1, 10)]
player = "X"
for turn in range(9):
    show(board)
    while True:
        move = input(f"Player {player}, choose a position (1-9): ").strip()
        if move in board and move not in ("X", "O"):
            break
        print("Invalid move, try again")
    board[int(move) - 1] = player
    if has_won(board, player):
        show(board)
        print("Player", player, "wins!")
        break
    player = "O" if player == "X" else "X"
else:
    show(board)
    print("Match draw!")

# 13. Minimax algorithm for gaming (Tic Tac Toe: you are O, computer is X)
WINS = [(0, 1, 2), (3, 4, 5), (6, 7, 8),
        (0, 3, 6), (1, 4, 7), (2, 5, 8),
        (0, 4, 8), (2, 4, 6)]


def show(board):
    for i in range(0, 9, 3):
        print(" ".join(cell if cell != " " else str(i + j + 1)
                       for j, cell in enumerate(board[i:i + 3])))
    print()


def winner(board):
    for a, b, c in WINS:
        if board[a] != " " and board[a] == board[b] == board[c]:
            return board[a]
    return None


def minimax(board, maximizing):
    win = winner(board)
    if win == "X":
        return 1
    if win == "O":
        return -1
    if " " not in board:
        return 0
    scores = []
    for i in range(9):
        if board[i] == " ":
            board[i] = "X" if maximizing else "O"
            scores.append(minimax(board, not maximizing))
            board[i] = " "
    return max(scores) if maximizing else min(scores)


def best_move(board):
    best_score, move = -2, None
    for i in range(9):
        if board[i] == " ":
            board[i] = "X"
            score = minimax(board, False)
            board[i] = " "
            if score > best_score:
                best_score, move = score, i
    return move


board = [" "] * 9
human_turn = True
show(board)
while winner(board) is None and " " in board:
    if human_turn:
        move = input("Your move (1-9): ").strip()
        if move not in list("123456789") or board[int(move) - 1] != " ":
            print("Invalid move, try again")
            continue
        board[int(move) - 1] = "O"
    else:
        move = best_move(board)
        board[move] = "X"
        print("Computer plays", move + 1)
    show(board)
    human_turn = not human_turn

result = winner(board)
print({"X": "Computer wins!", "O": "You win!", None: "Match draw!"}[result])



import math
import os

def make_board():
    return [' '] * 9

WINNING_COMBOS = [
    [0, 1, 2], [3, 4, 5], [6, 7, 8],   # rows
    [0, 3, 6], [1, 4, 7], [2, 5, 8],   # cols
    [0, 4, 8], [2, 4, 6]               # diagonals
]

def check_winner(board):
    """Return 'X', 'O', 'draw', or None."""
    for a, b, c in WINNING_COMBOS:
        if board[a] == board[b] == board[c] != ' ':
            return board[a]
    if ' ' not in board:
        return 'draw'
    return None

def available_moves(board):
    return [i for i, cell in enumerate(board) if cell == ' ']

def print_board(board):
    """Pretty-print the board with grid lines and position hints."""
    os.system('cls' if os.name == 'nt' else 'clear')
    print("\n  Tic-Tac-Toe AI  |  You: X    AI: O\n")
    print("  Positions:           Board:\n")
    for row in range(3):
        pos_row = [str(row * 3 + col + 1) for col in range(3)]
        brd_row = [board[row * 3 + col] for col in range(3)]

        def fmt(cell, i):
            if cell == 'X': return f' \033[94mX\033[0m '
            if cell == 'O': return f' \033[91mO\033[0m '
            return f' {cell} '

        print("  " + " | ".join(f" {p} " for p in pos_row) +
              "     " + " | ".join(fmt(c, i) for i, c in enumerate(brd_row)))
        if row < 2:
            print("  ---+---+---           ---+---+---")
    print()



def minimax(board, depth, alpha, beta, is_maximizing):
    result = check_winner(board)
    if result == 'O':     return 10 - depth   # AI wins
    if result == 'X':     return depth - 10   # Human wins
    if result == 'draw':  return 0

    if is_maximizing:
        best = -math.inf
        for move in available_moves(board):
            board[move] = 'O'
            score = minimax(board, depth + 1, alpha, beta, False)
            board[move] = ' '
            best = max(best, score)
            alpha = max(alpha, best)
            if beta <= alpha:       # ✂ Beta cut-off — prune remaining branches
                break
        return best
    else:
        best = math.inf
        for move in available_moves(board):
            board[move] = 'X'
            score = minimax(board, depth + 1, alpha, beta, True)
            board[move] = ' '
            best = min(best, score)
            beta = min(beta, best)
            if beta <= alpha:       # ✂ Alpha cut-off — prune remaining branches
                break
        return best


def best_move(board):
    """Find the optimal move for the AI using minimax."""
    best_score = -math.inf
    chosen = None
    for move in available_moves(board):
        board[move] = 'O'
        score = minimax(board, 0, -math.inf, math.inf, False)
        board[move] = ' '
        if score > best_score:
            best_score = score
            chosen = move
    return chosen

def get_human_move(board):
    while True:
        try:
            pos = int(input("  Enter position (1-9): "))
            idx = pos - 1
            if 0 <= idx <= 8 and board[idx] == ' ':
                return idx
            print("  ⚠  That cell is taken or out of range. Try again.")
        except ValueError:
            print("  ⚠  Please enter a number between 1 and 9.")


def play():
    scores = {'X': 0, 'O': 0, 'draw': 0}

    print("\n  Welcome to Tic-Tac-Toe vs AI!")
    print("  You are \033[94mX\033[0m, the AI is \033[91mO\033[0m.")
    print("  The AI uses Minimax + Alpha-Beta Pruning — good luck!\n")

    while True:
        board = make_board()
        print_board(board)

        choice = input("  Do you want to go first? (y/n): ").strip().lower()
        human_first = choice != 'n'
        current = 'X' if human_first else 'O'

        winner = None
        while True:
            print_board(board)

            if current == 'X':
                print("  \033[94mYour turn (X)\033[0m")
                move = get_human_move(board)
                board[move] = 'X'
            else:
                print("  \033[91mAI is thinking…\033[0m")
                move = best_move(board)
                board[move] = 'O'
                print(f"  AI placed O at position {move + 1}")
                input("  Press Enter to continue…")

            winner = check_winner(board)
            if winner:
                break
            current = 'O' if current == 'X' else 'X'

        print_board(board)
        if winner == 'draw':
            print("  🤝 It's a draw! Great play!\n")
            scores['draw'] += 1
        elif winner == 'X':
            print("  🎉 You win! Impressive!\n")
            scores['X'] += 1
        else:
            print("  🤖 AI wins! The minimax never misses.\n")
            scores['O'] += 1

        print(f"  Score — You: {scores['X']}  |  Draws: {scores['draw']}  |  AI: {scores['O']}\n")

        again = input("  Play again? (y/n): ").strip().lower()
        if again != 'y':
            print("\n  Thanks for playing! 👋\n")
            break


if __name__ == '__main__':
    play()

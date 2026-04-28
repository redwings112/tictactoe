import math
import copy

X = "X"
O = "O"
EMPTY = None

def initial_state():
    return [[EMPTY, EMPTY, EMPTY],
            [EMPTY, EMPTY, EMPTY],
            [EMPTY, EMPTY, EMPTY]]

def player(board):
    """Returns player who has the next turn (X starts)."""
    count_x = sum(row.count(X) for row in board)
    count_o = sum(row.count(O) for row in board)
    return O if count_x > count_o else X

def actions(board):
    """Returns set of all possible actions (i, j) available."""
    return {(i, j) for i in range(3) for j in range(3) if board[i][j] == EMPTY}

def result(board, action):
    """Returns the board that results from making move (i, j)."""
    i, j = action
    if board[i][j] is not EMPTY:
        raise ValueError("Invalid move: spot already taken.")
    
    new_board = copy.deepcopy(board)
    new_board[i][j] = player(board)
    return new_board

def winner(board):
    """Returns the winner (X or O), or None."""
    # Check rows and columns
    for i in range(3):
        if board[i][0] == board[i][1] == board[i][2] != EMPTY:
            return board[i][0]
        if board[0][i] == board[1][i] == board[2][i] != EMPTY:
            return board[0][i]
    
    # Check diagonals
    if board[0][0] == board[1][1] == board[2][2] != EMPTY:
        return board[0][0]
    if board[0][2] == board[1][1] == board[2][0] != EMPTY:
        return board[0][2]
    
    return None

def terminal(board):
    """Returns True if game is over, False otherwise."""
    if winner(board) is not None:
        return True
    # If there are no empty spots, it's a draw
    if not any(EMPTY in row for row in board):
        return True
    return False

def utility(board):
    """Returns 1 if X has won, -1 if O has won, 0 otherwise."""
    win = winner(board)
    if win == X:
        return 1
    elif win == O:
        return -1
    else:
        return 0

def minimax(board):
    """Returns the optimal action for the current player."""
    if terminal(board):
        return None

    current_player = player(board)
    best_move = None

    if current_player == X:
        v = -math.inf
        for action in actions(board):
            # Start the recursion with alpha-beta
            min_val = min_value(result(board, action), -math.inf, math.inf)
            if min_val > v:
                v = min_val
                best_move = action
    else:
        v = math.inf
        for action in actions(board):
            max_val = max_value(result(board, action), -math.inf, math.inf)
            if max_val < v:
                v = max_val
                best_move = action
    
    return best_move
 
def max_value(board, alpha, beta):
    if terminal(board):
        return utility(board)
    v = -math.inf
    for action in actions(board):
        v = max(v, min_value(result(board, action), alpha, beta))
        alpha = max(alpha, v)
        if beta <= alpha:
            break
    return v

def min_value(board, alpha, beta):
    if terminal(board):
        return utility(board)
    v = math.inf
    for action in actions(board):
        v = min(v, max_value(result(board, action), alpha, beta))
        beta = min(beta, v)
        if beta <= alpha:
            break
    return 
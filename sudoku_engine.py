def validate_board(board):
    for i in range(81):
        coll = i % 9
        row = i // 9
        current_num = board[row][coll]
        if current_num != 0:
            board[row][coll] = 0
            if not is_valid(board, row, coll, current_num):
                board[row][coll] = current_num
                return False
            board[row][coll] = current_num
    return True


def is_valid(board, row, col, number):
    start_row = (row // 3) * 3
    start_col = (col // 3) * 3
    for i in range(start_row, start_row + 3):
        for j in range(start_col, start_col + 3):
            if number == board[i][j]:
                return False

    for i in range(9):
        if number == board[i][col]:
            return False

    if number in board[row]:
        return False
    return True


def find_empty(board):
    for r, row in enumerate(board):
        for c, coll in enumerate(row):
            if coll == 0:
                return (r, c)


def solve(board):
    empty = find_empty(board)
    if empty is None:
        return True
    
    empty_row, empty_col = empty
    for num in range(1,10):
        if is_valid(board, empty_row, empty_col, num):
            board[empty_row][empty_col] = num
            if solve(board):
                return True
            board[empty_row][empty_col] = 0
    return False
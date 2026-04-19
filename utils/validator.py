
def get_candidates(board, row, col):
    if board[row][col] != 0:
        return set()

    nums = set(range(1,10))

    nums -= set(board[row])
    nums -= {board[r][col] for r in range(9)}

    sr = (row//3)*3
    sc = (col//3)*3
    nums -= {board[r][c] for r in range(sr,sr+3) for c in range(sc,sc+3)}

    return nums

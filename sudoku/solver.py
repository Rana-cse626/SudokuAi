
from utils.validator import get_candidates

class SudokuSolver:

    def find_mrv(self, board):
        min_len = 10
        best = None
        best_candidates = None

        for r in range(9):
            for c in range(9):
                if board[r][c] == 0:
                    cand = get_candidates(board,r,c)
                    l = len(cand)

                    if l == 0:
                        return None, None

                    if l < min_len:
                        min_len = l
                        best = (r,c)
                        best_candidates = cand

        return best, best_candidates

    def solve(self, board, visualize=None):

        cell, candidates = self.find_mrv(board)

        if cell is None:
            if all(board[r][c] != 0 for r in range(9) for c in range(9)):
                return True
            return False

        r,c = cell

        for num in candidates:
            board[r][c] = num

            if visualize:
                visualize(board,r,c)

            if self.solve(board, visualize):
                return True

            board[r][c] = 0

            if visualize:
                visualize(board,r,c)

        return False

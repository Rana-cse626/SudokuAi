
import random
from sudoku.solver import SudokuSolver

class SudokuGenerator:

    def generate_full(self):
        board = [[0]*9 for _ in range(9)]
        solver = SudokuSolver()
        solver.solve(board)
        return board

    def make_puzzle(self, difficulty="medium"):
        board = self.generate_full()

        if difficulty == "easy":
            remove = 35
        elif difficulty == "hard":
            remove = 55
        else:
            remove = 45

        while remove > 0:
            r = random.randint(0,8)
            c = random.randint(0,8)
            if board[r][c] != 0:
                board[r][c] = 0
                remove -= 1

        return board

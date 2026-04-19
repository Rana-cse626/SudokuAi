
import tkinter as tk
import time
from sudoku.generator import SudokuGenerator
from sudoku.solver import SudokuSolver

class SudokuGUI:

    def __init__(self, root):

        self.root = root
        self.root.title("AI Sudoku Solver (Animated)")

        self.generator = SudokuGenerator()
        self.solver = SudokuSolver()

        self.entries = []
        self.fixed = [[False]*9 for _ in range(9)]

        board_frame = tk.Frame(root)
        board_frame.pack()

        for r in range(9):
            row=[]
            for c in range(9):

                e=tk.Entry(board_frame,width=3,font=("Arial",18),justify="center",bg="white")
                e.grid(row=r,column=c,padx=1,pady=1)

                e.bind("<KeyRelease>", lambda event, rr=r, cc=c: self.user_input(rr,cc))

                row.append(e)

            self.entries.append(row)

        control = tk.Frame(root)
        control.pack(pady=5)

        self.diff = tk.StringVar(value="medium")

        tk.OptionMenu(control,self.diff,"easy","medium","hard").grid(row=0,column=0)
        tk.Button(control,text="Generate",command=self.generate).grid(row=0,column=1)
        tk.Button(control,text="Solve",command=self.solve).grid(row=0,column=2)
        tk.Button(control,text="Reset",command=self.reset).grid(row=0,column=3)

    def user_input(self,r,c):
        if not self.fixed[r][c]:
            val=self.entries[r][c].get()
            if val:
                self.entries[r][c].config(bg="#ff9999")
            else:
                self.entries[r][c].config(bg="white")

    def read(self):
        board=[]
        for r in range(9):
            row=[]
            for c in range(9):
                v=self.entries[r][c].get()
                row.append(int(v) if v else 0)
            board.append(row)
        return board

    def draw(self,board):
        for r in range(9):
            for c in range(9):

                e=self.entries[r][c]

                if board[r][c]!=0:
                    e.delete(0,tk.END)
                    e.insert(0,str(board[r][c]))

                    if self.fixed[r][c]:
                        e.config(bg="#fff59d")
                    else:
                        e.config(bg="#90EE90")

                else:
                    e.delete(0,tk.END)
                    e.config(bg="white")

    def visualize(self,board,r,c):

        if self.fixed[r][c]:
            return

        e=self.entries[r][c]

        if board[r][c]==0:
            e.delete(0,tk.END)
            e.config(bg="white")
        else:
            e.delete(0,tk.END)
            e.insert(0,str(board[r][c]))
            e.config(bg="#90EE90")

        self.root.update()
        time.sleep(0.03)

    def generate(self):

        board=self.generator.make_puzzle(self.diff.get())

        for r in range(9):
            for c in range(9):
                self.fixed[r][c] = board[r][c] != 0

        self.draw(board)

    def solve(self):

        board=self.read()
        self.solver.solve(board,self.visualize)
        self.draw(board)

    def reset(self):

        for r in range(9):
            for c in range(9):
                self.entries[r][c].delete(0,tk.END)
                self.entries[r][c].config(bg="white")
                self.fixed[r][c] = False

def run_app():
    root=tk.Tk()
    SudokuGUI(root)
    root.mainloop()

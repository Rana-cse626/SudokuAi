# 🧩 AI Sudoku Solver & Generator

An intelligent Sudoku solver and puzzle generator built using **Backtracking** and **MRV (Minimum Remaining Values) heuristic**, with a simple GUI for visualization.

---

## 📌 Features

* ✅ Solve any valid Sudoku puzzle
* 🧠 Uses Classic-AI techniques (Backtracking + MRV)
* 🎯 Efficient constraint satisfaction approach
* 🎲 Generate Sudoku puzzles
* 🖥️ GUI-based interactive interface
* 🔍 Step-by-step solving visualization

---

## 🏗️ Project Structure

```
├── gui/           # GUI implementation
├── sudoku/        # Solver & generator logic
├── utils/         # Helper functions
├── main.py        # Entry point
├── requirements   # Dependencies
```

* The app starts from **main.py** 
* Uses **NumPy** as dependency 

---

## 🚀 How It Works

### 🔹 Sudoku as a CSP

* 81 variables (cells)
* Domain: numbers 1–9
* Constraints:

  * No duplicates in rows
  * No duplicates in columns
  * No duplicates in 3×3 grids

---

### 🔹 Algorithm Used

#### 1. Backtracking

* Try numbers from 1–9
* Check constraints
* Recursively solve
* Backtrack if invalid

#### 2. MRV Heuristic

* Select the cell with the **fewest possible values**
* Reduces search space
* Improves performance

---

## ▶️ Run the Project

### 1. Clone the repo

```bash
git clone https://github.com/your-username/sudoku-ai.git
cd sudoku-ai
```

### 2. Install dependencies

```bash
pip install -r requirements
```

### 3. Run the app

```bash
python main.py
```

---

## 🖥️ GUI Preview


<p align="center">
  <b>Input Screen</b><br>
  <img src="assets/preview1.png" width="400"/>
</p>

<p align="center">
  <b>Solution Output</b><br>
  <img src="assets/preview2.png" width="400"/>
</p>

---

## 📊 Complexity

* Worst Case Time: **O(9^n)**
* Optimized using MRV heuristic
* Practical performance is much faster

---

## ⚠️ Limitations

* No uniqueness check for generated puzzles
* Random puzzle generation

---

## 📌 Future Improvements

* Add difficulty levels
* Ensure unique solutions
* Improve UI/UX
* Add web version

---

## ⭐ Conclusion

This project demonstrates how **AI techniques** can efficiently solve constraint-based problems like Sudoku using:

* Backtracking (guarantees correctness)
* MRV heuristic (improves speed)

---

## 🙌 Acknowledgment

Built as part of an academic project to explore **Constraint Satisfaction Problems (CSP)** and algorithm optimization.

---

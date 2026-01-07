"""
N-Queens Comparative Analysis
Methods:
1. Brute Force
2. Backtracking (Board Scanning)
3. Optimized Backtracking (Hashing)

Logs:
- Number of solutions
- States / checks performed
- Time taken
"""

import time
from itertools import product


# ------------------------------------------------------------
# METHOD 1: BRUTE FORCE
# ------------------------------------------------------------

def is_valid_bruteforce(board):
    n = len(board)
    for i in range(n):
        for j in range(i + 1, n):
            if board[i] == board[j]:  # same column
                return False
            if abs(board[i] - board[j]) == abs(i - j):  # diagonal
                return False
    return True


def nqueens_bruteforce(n):
    start = time.perf_counter()
    solutions = 0
    states_checked = 0

    for board in product(range(n), repeat=n):
        states_checked += 1
        if len(set(board)) == n:  # one queen per column
            if is_valid_bruteforce(board):
                solutions += 1

    end = time.perf_counter()

    return {
        "method": "Brute Force",
        "solutions": solutions,
        "states_checked": states_checked,
        "time_taken_sec": end - start
    }


# ------------------------------------------------------------
# METHOD 2: BACKTRACKING (BOARD SCANNING)
# ------------------------------------------------------------

def nqueens_backtracking(n):
    board = [[0]*n for _ in range(n)]
    solutions = 0
    safety_checks = 0

    def is_safe(row, col):
        nonlocal safety_checks
        safety_checks += 1

        for i in range(row):
            if board[i][col]:
                return False

        i, j = row - 1, col - 1
        while i >= 0 and j >= 0:
            if board[i][j]:
                return False
            i -= 1
            j -= 1

        i, j = row - 1, col + 1
        while i >= 0 and j < n:
            if board[i][j]:
                return False
            i -= 1
            j += 1

        return True

    def solve(row):
        nonlocal solutions
        if row == n:
            solutions += 1
            return

        for col in range(n):
            if is_safe(row, col):
                board[row][col] = 1
                solve(row + 1)
                board[row][col] = 0

    start = time.perf_counter()
    solve(0)
    end = time.perf_counter()

    return {
        "method": "Backtracking",
        "solutions": solutions,
        "safety_checks": safety_checks,
        "time_taken_sec": end - start
    }


# ------------------------------------------------------------
# METHOD 3: OPTIMIZED BACKTRACKING (HASHING)
# ------------------------------------------------------------

def nqueens_optimized(n):
    col = [False] * n
    diag1 = [False] * (2 * n)
    diag2 = [False] * (2 * n)

    solutions = 0
    checks = 0

    def solve(row):
        nonlocal solutions, checks
        if row == n:
            solutions += 1
            return

        for c in range(n):
            checks += 1
            if not col[c] and not diag1[row - c + n] and not diag2[row + c]:
                col[c] = diag1[row - c + n] = diag2[row + c] = True
                solve(row + 1)
                col[c] = diag1[row - c + n] = diag2[row + c] = False

    start = time.perf_counter()
    solve(0)
    end = time.perf_counter()

    return {
        "method": "Optimized Backtracking",
        "solutions": solutions,
        "checks": checks,
        "time_taken_sec": end - start
    }


# ------------------------------------------------------------
# RUN & LOG COMPARISON
# ------------------------------------------------------------

def run_comparison(n):
    print(f"\n===== N = {n} =====")

    if n <= 5:
        print(nqueens_bruteforce(n))
    else:
        print("Brute Force skipped (N too large)")

    print(nqueens_backtracking(n))
    print(nqueens_optimized(n))


# ------------------------------------------------------------
# MAIN
# ------------------------------------------------------------

if __name__ == "__main__":
    for N in [4, 5, 6, 7, 8]:
        run_comparison(N)

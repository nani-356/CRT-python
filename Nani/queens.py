# n queens problem
def solve_n_queens(n):
    def is_safe(queens, row, col):
        for r, c in enumerate(queens):
            if c == col or abs(c - col) == abs(r - row):
                return False
        return True

    def backtrack(row, queens):
        if row == n:
            solutions.append(queens)
            return
        for col in range(n):
            if is_safe(queens, row, col):
                backtrack(row + 1, queens + [col])

    solutions = []
    backtrack(0, [])
    return solutions
n = 4
solutions = solve_n_queens(n)
for sol in solutions:
    for i in sol:
        print('.' * i + 'Q' + '.' * (n - i - 1))
    print()

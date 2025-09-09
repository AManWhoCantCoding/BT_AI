# nqueens_backtracking.py

def is_safe(board, row, col, n):
    for i in range(row):
        if board[i] == col or abs(board[i]-col) == abs(i-row):
            return False
    return True

def solve_nqueens(n):
    board = [-1]*n
    solutions = []

    def backtrack(row):
        if row == n:
            solutions.append(board[:])
            return
        for col in range(n):
            if is_safe(board,row,col,n):
                board[row]=col
                backtrack(row+1)
                board[row]=-1
    backtrack(0)
    return solutions

def print_board(sol):
    n=len(sol)
    for i in range(n):
        print(" ".join("Q" if sol[i]==j else "." for j in range(n)))
    print()

if __name__ == "__main__":
    n=8
    sols = solve_nqueens(n)
    print(f"One {n}-Queens solution:")
    print_board(sols[0])
    print("Total solutions:", len(sols))

class Solution:
    def solveNQueens(self, n: int) -> List[List[str]]:
        solutions=[]
        
        board = [["."]*n for _ in range(n)]
        cols_taken = [False] * n
        rows_taken = [False] * n
        pos_diag_taken = [False] * (2*n)
        neg_diag_taken = [False] * (2*n)

        def back_track(r):
            if r == n:
                solutions.append(["".join(row) for row in board])
                return
            for c in range(n):
                # check if safe
                if not cols_taken[c] and not rows_taken[r] and not pos_diag_taken[r+c] and not neg_diag_taken[r-c+n]:
                    cols_taken[c] = True
                    rows_taken[r] = True
                    pos_diag_taken[r+c] = True
                    neg_diag_taken[r-c+n] = True
                    board[r][c]="Q"

                    back_track(r+1)
                    
                    cols_taken[c] = False
                    rows_taken[r] = False
                    pos_diag_taken[r+c] = False
                    neg_diag_taken[r-c+n] = False
                    board[r][c]="."
        
        back_track(0)
        return solutions




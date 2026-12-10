class Solution:
    def exist(self, board: list[list[str]], word: str) -> bool:
        n, m = len(board), len(board[0])

        def dfs(row: int, col: int, pos: int) -> bool:
            if pos == len(word):
                return True

            for x, y in [(-1, 0), (1, 0), (0, 1), (0, -1)]:
                n_row, n_col = row + x, col + y
                if not (0 <= n_row < n and 0 <= n_col < m) or board[n_row][n_col] == "#" or board[n_row][n_col] != word[pos]:
                    continue
                
                tmp = board[n_row][n_col]
                board[n_row][n_col] = "#"
                if dfs(n_row, n_col, pos + 1):
                    return True
                board[n_row][n_col] = tmp
                
            return False

        
        for i in range(n):
            for j in range(m):
                if board[i][j] == word[0]:
                    tmp = board[i][j]
                    board[i][j] = "#"
                    if dfs(i, j, 1):
                        return True
                    board[i][j] = tmp
        
        return False
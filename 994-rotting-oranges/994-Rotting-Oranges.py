from collections import deque
class Solution:
    def orangesRotting(self, grid: list[list[int]]) -> int:
        n, m = len(grid), len(grid[0])
        fresh_oranges = 0
        
        que = deque()
        for i in range(n):
            for j in range(m):
                if grid[i][j] == 1:
                    fresh_oranges += 1
                elif grid[i][j] == 2:
                    que.append((i, j))
        
        timer = 0
        while que:
            for _ in range(len(que)):
                row, col = que.popleft()
                for x, y in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
                    n_row, n_col = row + x, col + y
                    if not (0 <= n_row < n and 0 <= n_col < m) \
                        or grid[n_row][n_col] == 0 or grid[n_row][n_col] == 2:
                        continue
                    
                    grid[n_row][n_col] = 2
                    fresh_oranges -= 1
                    que.append((n_row, n_col))
            if que:
                timer += 1
        
        return -1 if fresh_oranges > 0 else timer
class Solution:
    def convert(self, s: str, numRows: int) -> str:
        if numRows == 1:
            return s
        
        rows = [[] for _ in range(numRows)]
        row, step = 0, 1
        for i in range(len(s)):
            rows[row].append(s[i])

            row += step
            if row >= numRows or row < 0:
                step *= -1
                row += step
                row += step
        
        return ''.join(''.join(row) for row in rows)
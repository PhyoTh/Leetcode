class Solution:
    '''
    [1 2 3]
    [4 5 6]
    [7 8 9]

    [1 4 7]
    [2 5 8]
    [3 6 9]
    '''
    def rotate(self, matrix: list[list[int]]) -> None:
        """
        Do not return anything, modify matrix in-place instead.
        """
        n = len(matrix)
        for i in range(n): # (i, i) traverse diag
            for j in range(i + 1, n): # i -> n-1; row
                matrix[i][j], matrix[j][i] = matrix[j][i], matrix[i][j]
        
        for i in range(n):
            matrix[i] = matrix[i][::-1]
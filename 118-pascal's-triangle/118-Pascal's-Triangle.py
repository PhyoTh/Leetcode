import math
class Solution:
    def generate(self, numRows: int) -> list[list[int]]:
        result = [[1]]

        for i in range(1, numRows):
            length = 2 + (i - 1)
            arr = [1] * length
            for j in range(1, length - 1):
                arr[j] = math.comb(i, j)
            result.append(arr)

        return result
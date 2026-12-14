class Solution:
    '''
       4 5 6
       1 2 3
          8

    '''
    def multiply(self, num1: str, num2: str) -> str:
        n1, n2 = len(num1), len(num2)
        result = [0] * (n1 + n2)

        for i in range(n1 - 1, -1, -1):
            for j in range(n2 - 1, -1, -1):
                s = int(num1[i]) * int(num2[j]) + result[i + j + 1]
                result[i + j + 1] = s % 10 # replace
                result[i + j] += s // 10 # push carry
        
        k = 0
        while k < len(result) - 1 and result[k] == 0:
            k += 1
        return ''.join(map(str, result[k:]))
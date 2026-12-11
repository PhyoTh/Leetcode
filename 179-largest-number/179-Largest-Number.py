class Key:
    def __init__(self, s):
        self.s = s
    
    def __lt__(self, other):
        return self.s + other.s > other.s + self.s

class Solution:
    def largestNumber(self, nums: list[int]) -> str:
        strs = [str(n) for n in nums]
        strs.sort(key=Key)
        result = ''.join(strs)
        return result if int(result) != 0 else "0"
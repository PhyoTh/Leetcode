from collections import deque
class Solution:
    def nextGreaterElements(self, nums: list[int]) -> list[int]:
        n = len(nums)
        result = [-1] * n

        que = deque()
        for i in range(2 * n):
            while que and nums[que[-1]] < nums[i % n]:
                index = que.pop()
                result[index] = nums[i % n]
            if i < n:
                que.append(i)
        
        return result
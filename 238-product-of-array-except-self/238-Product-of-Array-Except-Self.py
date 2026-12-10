class Solution:
    def productExceptSelf(self, nums: list[int]) -> list[int]:
        n = len(nums)
        result = [1] * n

        for i in range(1, n):
            result[i] = result[i - 1] * nums[i - 1]
        
        prev = nums[-1]
        for i in range(n - 2, -1, -1):
            result[i] = result[i] * prev
            prev *= nums[i]
        return result
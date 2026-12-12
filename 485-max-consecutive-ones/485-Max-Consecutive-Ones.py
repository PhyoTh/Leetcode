class Solution:
    def findMaxConsecutiveOnes(self, nums: list[int]) -> int:
        result = 0
        count = 0
        for i in range(len(nums)):
            if nums[i] == 0:
                count = 0
                continue
            count += 1
            result = max(result, count)

        return result
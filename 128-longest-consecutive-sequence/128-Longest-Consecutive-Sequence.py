class Solution:
    def longestConsecutive(self, nums: list[int]) -> int:
        nums_set = set(nums)
        result = 0
        for num in nums_set:
            if num - 1 in nums_set:
                continue
            
            count = 1
            while num + count in nums_set:
                count += 1

            result = max(result, count)
        
        return result
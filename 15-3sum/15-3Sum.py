'''
[-4, -1, -1, 0, 1, 2]
'''
class Solution:
    def threeSum(self, nums: list[int]) -> list[list[int]]: # time: O(n ^ 2), space = O(n)
        nums.sort() # O(n logn)
        result = []
        n = len(nums)

        for i in range(n): # O(n)
            if nums[i] > 0:
                break
            if i > 0 and nums[i] == nums[i - 1]:
                continue
            
            seen = {}
            for j in range(i + 1, n): # O(n)
                if nums[j] in seen:
                    triplet = [nums[i], seen[nums[j]], nums[j]]
                    if not result or triplet != result[-1]:
                        result.append(triplet)
                
                diff = - nums[i] - nums[j]
                seen[diff] = nums[j]
    
        return result
class Solution:
    def singleNonDuplicate(self, nums: List[int]) -> int:
        lo, hi = 0, len(nums)
        while lo < hi:
            mid = (lo + hi) // 2
            
            if mid - 1 >= 0 and nums[mid] == nums[mid - 1]:
                if mid % 2 == 0:
                    hi = mid
                else:
                    lo = mid + 1
            elif mid + 1 < len(nums) and nums[mid] == nums[mid + 1]:
                if mid % 2 == 0:
                    lo = mid + 1
                else:
                    hi = mid
            else:
                return nums[mid]
        return -1
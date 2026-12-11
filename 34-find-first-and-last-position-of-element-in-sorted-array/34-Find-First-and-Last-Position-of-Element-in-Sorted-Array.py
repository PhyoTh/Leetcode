class Solution:
    def searchRange(self, nums: list[int], target: int) -> list[int]:
        def bSearch(find_left: bool) -> int:
            lo, hi = 0, len(nums) - 1
            index = -1
            while lo <= hi:
                mid = (lo + hi) // 2

                if nums[mid] < target:
                    lo = mid + 1
                elif nums[mid] > target:
                    hi = mid - 1
                else:
                    index = mid
                    if find_left:
                        hi = mid - 1
                    else:
                        lo = mid + 1
            return index
        
        left = bSearch(True)
        right = bSearch(False)
        return [left, right]
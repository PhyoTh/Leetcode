from collections import defaultdict
class Solution:
    def fourSumCount(self, nums1: list[int], nums2: list[int], nums3: list[int], nums4: list[int]) -> int:
        result = 0
        n = len(nums1)
        
        cross_sum = {}
        for i in range(n):
            for j in range(n):
                target = nums1[i] + nums2[j]
                cross_sum[target] = cross_sum.get(target, 0) + 1

        for i in range(n):
            for j in range(n):
                target = - (nums3[i] + nums4[j])
                if target in cross_sum:
                    result += cross_sum[target]
        return result
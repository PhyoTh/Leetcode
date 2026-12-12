class Solution:
    def nextGreaterElement(self, nums1: list[int], nums2: list[int]) -> list[int]:
        stack = []
        freq_map = {}

        for i in range(len(nums2)):
            while stack and nums2[i] > nums2[stack[-1]]:
                pos = stack.pop()
                freq_map[nums2[pos]] = nums2[i]
            stack.append(i)
        while stack:
            pos = stack.pop()
            freq_map[nums2[pos]] = -1
        
        result = []
        for num in nums1:
            result.append(freq_map[num])
        return result
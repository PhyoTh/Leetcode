class Solution:
    def maxArea(self, height: list[int]) -> int:
        left, right = 0, len(height) - 1
        area = 0

        while left < right:
            cur_area = (right - left) * min(height[left], height[right])
            area = max(area, cur_area)

            if height[left] < height[right]:
                left += 1
            else:
                right -= 1

        return area
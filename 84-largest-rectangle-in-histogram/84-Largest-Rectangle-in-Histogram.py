class Solution:
    def largestRectangleArea(self, heights: list[int]) -> int:
        stack = []
        max_area = 0
        for i, height in enumerate(heights):
            p_index = None
            while stack and stack[-1][1] > height:
                p_index, p_height = stack.pop()
                max_area = max(max_area, (i - p_index) * p_height)
            
            stack.append((i if p_index == None else p_index, height))
        
        while stack:
            index, height = stack.pop()
            max_area = max(max_area, (len(heights) - index) * height)

        return max_area
class NumArray:
    '''
    [-2, 0, 3, -5, 2, -1]
            ^          ^
    [-2, -2, 1, -4, -2, -3]
    '''
    def __init__(self, nums: list[int]):
        self.prefix_sum = [0 for _ in range(len(nums))]
        self.prefix_sum[0] = nums[0]

        for i in range(1, len(nums)):
            self.prefix_sum[i] = self.prefix_sum[i - 1] + nums[i]
    
    def sumRange(self, left: int, right: int) -> int:
        return self.prefix_sum[right] if left == 0 else self.prefix_sum[right] - self.prefix_sum[left - 1]

# Your NumArray object will be instantiated and called as such:
# obj = NumArray(nums)
# param_1 = obj.sumRange(left,right)
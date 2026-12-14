import random
class Solution:

    def __init__(self, w: list[int]):
        self.prefix_sum = [0] * len(w)
        self.prefix_sum[0] = w[0]
        for i in range(1, len(w)):
            self.prefix_sum[i] = self.prefix_sum[i - 1] + w[i]

    def pickIndex(self) -> int:
        r = random.uniform(0, self.prefix_sum[-1])

        lo, hi = 0, len(self.prefix_sum)
        while lo < hi:
            mid = (lo + hi) // 2

            if self.prefix_sum[mid] < r:
                lo = mid + 1
            else:
                hi = mid
        return lo


# Your Solution object will be instantiated and called as such:
# obj = Solution(w)
# param_1 = obj.pickIndex()
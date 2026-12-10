class Solution:
    def mySqrt(self, x: int) -> int:
        if x == 0 or x == 1:
            return x
        
        ans = float('-inf')
        lo, hi = 0, x
        while lo <= hi:
            mid = (lo + hi) // 2

            if mid * mid <= x:
                ans = max(ans, mid)
                lo = mid + 1
            else:
                hi = mid - 1
        return ans
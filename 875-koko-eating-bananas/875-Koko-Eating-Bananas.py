class Solution:
    '''
    [1, 1], h = 1
    lo, hi = 0, 1
    mid = 0
    '''
    def minEatingSpeed(self, piles: list[int], h: int) -> int:
        lo, hi = 1, max(piles)

        while lo <= hi: # O(log n)
            mid = (lo + hi) // 2

            hours = 0
            for pile in piles: # O(n)
                hours += pile // mid
                if pile % mid > 0:
                    hours += 1
            
            if hours <= h:
                hi = mid - 1
            else:
                lo = mid + 1
        return lo
class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        '''
        you can buy and sell at the same day

        [7, 1, 5, 3, 6, 4]
          -6 +4 -2 +3 -2
        +7
        [1, 2, 3, 4]
          +1 +1 +1
        +3
        '''
        profit = 0
        for i in range(len(prices) - 1):
            diff = prices[i + 1] - prices[i]
            if diff > 0:
                profit += diff
        return profit
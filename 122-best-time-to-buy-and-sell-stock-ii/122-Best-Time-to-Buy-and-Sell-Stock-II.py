class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        '''
        dp[i] = maximum profit so far at day ith

        [7, 1, 5, 3, 6, 4]
                     ^
        
        [0, 0, 4, 2, 5, 0]
        '''
        n = len(prices)
        dp = [0] * n
        
        best = - prices[0] + dp[0]
        for i in range(1, n):
            dp[i] = max(dp[i - 1], prices[i] + best)
            best = max(best, - prices[i] + dp[i])
        return dp[n - 1]
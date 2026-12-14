class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        lowest = float('inf')
        highest = 0
        for price in prices:
            if price < lowest:
                lowest = price
            elif price - lowest > highest:
                highest = price - lowest
        
        return highest
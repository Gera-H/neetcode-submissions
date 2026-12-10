class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        lowPrice = prices[0]
        maxProfit = 0

        for i in range(1, len(prices)):
            profit = prices[i] - lowPrice
            maxProfit = max(maxProfit, profit)
            lowPrice = min(prices[i], lowPrice)
            
        return maxProfit
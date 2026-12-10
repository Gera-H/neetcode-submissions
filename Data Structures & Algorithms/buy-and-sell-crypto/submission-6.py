class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        maxProfit = 0
        sell = 0
        # buy = 0

        for i in range(len(prices)):
            for j in range(i, len(prices)):
                profit = prices[j] - prices[i]
                print(prices[j])
                maxProfit = max(maxProfit, profit)
            
        return maxProfit
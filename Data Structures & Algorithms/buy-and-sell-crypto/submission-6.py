class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        l, maxProfit = 0, 0

        for r in range(len(prices)):
            profit = prices[r] - prices[l]
            print(prices[l], prices[r], profit)
            maxProfit = max(maxProfit, profit)
            if prices[l] >= prices[r]:
                l = r
        
        return maxProfit
            
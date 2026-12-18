class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        if len(prices) == 1:
            return 0
        
        maxProfit = 0
        bPrice = prices[0]
        for i in range(1, len(prices)):
            if prices[i] - bPrice > maxProfit:
                maxProfit = prices[i] - bPrice
            if prices[i] - bPrice < 0:
                bPrice = prices[i]

        return maxProfit
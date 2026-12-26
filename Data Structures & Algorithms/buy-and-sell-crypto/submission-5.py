class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        pre = 10001
        best = 0
        l = 0
        for i in range(len(prices)):
            profit = prices[i] - pre
            best = max(best, profit)
            pre = min(pre, prices[i])
        return best






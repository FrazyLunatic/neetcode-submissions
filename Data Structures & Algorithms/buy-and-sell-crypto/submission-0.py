class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        left = 0
        right = left + 1
        best = 0
        while right <= len(prices) -1:
            if prices[left] < prices[right]:
                max_profit = prices[right] - prices[left]
                best = max(best, max_profit)
                
            else:
                left = right
            right += 1
        return best

                
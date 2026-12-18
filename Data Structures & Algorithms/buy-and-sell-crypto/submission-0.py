class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        min_price = prices[0]
        max_profit = 0

        for idx,val in enumerate(prices[1:]):
            max_profit = max(max_profit,val - min_price)
            min_price = min(min_price,val)
        return max_profit


        
class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        profit=0
        buy=prices[0]
        for price in prices:
            if buy>price:
                buy=price
            cur_profit=price-buy
            profit=max(profit,cur_profit)
        return profit
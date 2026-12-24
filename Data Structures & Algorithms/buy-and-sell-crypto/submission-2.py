class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        profit=0
        buy=prices[0]
        for price in prices:
            if buy>price:
                buy=price
            current_profit=price-buy
            if current_profit>profit:
                profit=current_profit
        return profit
        

       
       
        






class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        min_prices=float('inf')
        max_price=0
        for x in prices:
            if x<min_prices:
                min_prices=x
            elif x>min_prices:
                max_prices= x-min_prices
                if max_prices>max_price:
                    max_price=max_prices
        return max_price


        
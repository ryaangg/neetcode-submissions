class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        if len(prices) == 1:
            return 0
        l,r = 0,1
        while r < len(prices) and prices[l] > prices[r]:
            l,r = l+1,r+1
        profits = [0]
        while r < len(prices):
            profits.append(prices[r] - prices[l])
            if prices[l] > prices[r]:
                l=r
            r += 1
        return max(profits)




        
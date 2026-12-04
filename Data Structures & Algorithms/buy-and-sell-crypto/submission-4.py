class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        # sliding window
        # because a cheaper buying price is always good for expolring better option
        if len(prices) < 2:
            return 0 # only not buying option

        b, s = 0, 1
        maxP = 0
        while s < len(prices):
            if prices[b] < prices[s]:
                maxP = max(maxP, prices[s] - prices[b])
            else:
                b = s
            s += 1
        return maxP

















        # # two pointers
        # if len(prices) < 2:
        #     return 0
        # buy, sell
        b, s = 0,1
        mp = 0
        while s < len(prices):
            if prices[b] < prices[s]:
                p = prices[s] - prices[b]
                mp = max(mp, p)
            else:
                b = s
            s += 1
        return mp



        
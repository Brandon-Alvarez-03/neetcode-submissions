class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        # two pointer O(n) O(1) sol'n
        # compare lefts and rights and calc diff, r will increment no matter what
        # l only increments if negative profit
        # replace max prof
        max_profit = 0
        l, r = 0, 1
        while r < len(prices):
            # profitable?
            if prices[l] < prices[r]: # this indicates profitability
                profit = prices[r] - prices[l]
                max_profit = max(max_profit, profit)
            else:
                l = r # if not profitable then the buy pointer (left) must be moved all the way to right
            r += 1 # sell must be moved no matter what
        return max_profit
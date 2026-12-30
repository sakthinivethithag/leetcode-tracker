# Last updated: 12/30/2026, 9:17:12 AM
1class Solution:
2    def maxProfit(self, prices):
3        buy = prices[0]
4        profit = 0
5
6        for price in prices:
7            if price < buy:
8                buy = price
9
10            current = price - buy
11
12            if current > profit:
13                profit = current
14
15        return profit
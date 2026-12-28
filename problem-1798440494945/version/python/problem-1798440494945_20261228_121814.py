# Last updated: 12/28/2026, 12:18:14 PM
1class Solution(object):
2    def arraySign(self, nums):
3        product=1
4        for i in nums:
5            product=product*i
6        if product>=1:
7            return 1
8        elif product==0:
9            return 0
10        else:
11            return -1
12        
13        
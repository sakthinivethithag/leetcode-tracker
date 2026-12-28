# Last updated: 12/28/2026, 11:54:05 AM
1class Solution(object):
2    def maxProduct(self, nums):
3        largest=0
4        second=0
5        for i in nums:
6            if i > largest:
7                second=largest
8                largest=i
9            elif i > second:
10                second=i
11        return (largest-1)*(second-1)
12
13        
14               
15
16        
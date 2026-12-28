# Last updated: 12/28/2026, 12:00:19 PM
1class Solution(object):
2    def maxProduct(self, nums):
3        fl=max(nums)
4        nums.remove(fl)
5        sl=max(nums)
6        return (fl-1)*(sl-1)
7
8        
9               
10
11        
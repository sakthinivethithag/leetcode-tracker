# Last updated: 12/30/2026, 10:07:49 AM
1class Solution(object):
2    def singleNumber(self, nums):
3        for i in nums:
4            if nums.count(i)==1:
5                return i
6
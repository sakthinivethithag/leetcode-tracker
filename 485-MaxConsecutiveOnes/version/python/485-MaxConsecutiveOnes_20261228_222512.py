# Last updated: 12/28/2026, 10:25:12 PM
1class Solution(object):
2    def findMaxConsecutiveOnes(self, nums):
3       count=0
4       maximum=0
5       for num in nums:
6        if num==1:
7            count+=1
8        else:
9            count=0
10        maximum=max(count,maximum)
11       return maximum
12        
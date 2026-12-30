# Last updated: 12/30/2026, 11:57:17 AM
1class Solution(object):
2    def findDisappearedNumbers(self, nums):
3        result=[]
4        s=set(nums)
5        for i in range(1,len(nums)+1):
6            if i not in s:
7                result.append(i)
8        return result
9
10
11
12
13
14        
15        
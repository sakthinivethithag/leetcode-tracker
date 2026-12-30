# Last updated: 12/30/2026, 3:18:54 PM
1class Solution(object):
2    def thirdMax(self, nums):
3        nums=list(set(nums))
4        nums.sort(reverse=True)
5        if len(nums)>=3:
6            return nums[2]
7        else:
8            return nums[0]
9        
10
11
12        
# Last updated: 12/28/2026, 10:19:36 PM
1class Solution(object):
2    def containsDuplicate(self, nums):
3    
4        nums.sort()
5
6        for i in range(len(nums) - 1):
7            if nums[i] == nums[i + 1]:
8                return True
9
10        return False
11
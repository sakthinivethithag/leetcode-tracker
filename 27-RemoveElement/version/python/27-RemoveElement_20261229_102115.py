# Last updated: 12/29/2026, 10:21:15 AM
1class Solution:
2    def removeElement(self, nums, val):
3        i = 0
4        for j in range(len(nums)):
5            if nums[j] != val:
6                nums[i] = nums[j]
7                i += 1
8
9        return i
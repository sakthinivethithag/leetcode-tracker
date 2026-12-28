# Last updated: 12/28/2026, 9:15:08 PM
1class Solution:
2    def moveZeroes(self, nums):
3        count=nums.count(0)
4        for i in range(count):
5            nums.remove(0)
6            nums.append(0)
7
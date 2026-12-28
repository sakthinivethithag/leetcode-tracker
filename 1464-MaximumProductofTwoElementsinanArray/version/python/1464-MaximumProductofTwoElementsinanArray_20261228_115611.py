# Last updated: 12/28/2026, 11:56:11 AM
1class Solution(object):
2    def maxProduct(self, nums):
3      
4        nums.sort()
5        n=len(nums)
6        return(nums[n-1]-1)*(nums[n-2]-1)
7
8        
9               
10
11        
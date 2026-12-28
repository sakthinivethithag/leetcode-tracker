# Last updated: 12/28/2026, 10:03:12 PM
1class Solution(object):
2    def maximumProduct(self, nums):
3        nums.sort()
4        product1=nums[-1]*nums[-2]*nums[-3]
5        product2=nums[0]*nums[1]*nums[-1]
6        return max(product1,product2)
7        
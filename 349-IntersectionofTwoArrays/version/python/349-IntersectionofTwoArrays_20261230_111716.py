# Last updated: 12/30/2026, 11:17:16 AM
1class Solution(object):
2    def intersection(self, nums1, nums2):
3       a=set(nums1)
4       b=set(nums2)
5       return list(a & b)
6
7
8        
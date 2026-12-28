# Last updated: 12/28/2026, 2:13:12 PM
1class Solution(object):
2    def merge(self, nums1, m, nums2, n):
3       
4        for i in range(n):
5            nums1[m+i]=nums2[i]
6        nums1.sort()
7        
8        
9
10
11
12
13
14
15
16      
17        
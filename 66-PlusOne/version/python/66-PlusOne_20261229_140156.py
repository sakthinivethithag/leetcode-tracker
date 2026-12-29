# Last updated: 12/29/2026, 2:01:56 PM
1class Solution(object):
2    def plusOne(self, digits):
3        i=len(digits)-1
4        while i>=0:
5            if digits[i] < 9:
6                digits[i]+=1
7                return digits
8            digits[i] = 0
9            i-=1
10        return [1]+digits
11
12        
13        
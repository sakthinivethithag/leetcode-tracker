# Last updated: 12/31/2026, 10:28:43 AM
1class Solution:
2    def longestPalindrome(self, s):
3        longest=""
4        for i in range(len(s)):
5            for j in range(i,len(s)):
6                sub=s[i:j+1]
7                if sub==sub[::-1]:
8                   if len(sub)>len(longest):
9                       longest=sub
10        return longest
11            
12
13
14            
15
16        
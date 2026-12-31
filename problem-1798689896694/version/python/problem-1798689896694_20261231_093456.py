# Last updated: 12/31/2026, 9:34:56 AM
1class Solution(object):
2    def minLength(self, s):
3       while "AB" in s or "CD" in s:
4            s=s.replace("AB","")
5            s=s.replace("CD","")
6       return len(s)
7        
# Last updated: 12/31/2026, 3:08:19 PM
1class Solution:
2    def checkInclusion(self, s1, s2):
3        for i in range(len(s2) - len(s1) + 1):
4            sub = s2[i:i + len(s1)]
5
6            if sorted(sub) == sorted(s1):
7                return True
8
9        return False
# Last updated: 12/31/2026, 9:23:17 AM
1class Solution:
2    def backspaceCompare(self, s, t):
3        s1 = []
4        t1 = []
5
6        for ch in s:
7            if ch == "#":
8                if len(s1)>0:
9                    s1.pop()
10            else:
11                s1.append(ch)
12
13        for ch in t:
14            if ch == "#":
15                if len(t1)>0:
16                    t1.pop()
17            else:
18                t1.append(ch)
19
20        return s1 == t1
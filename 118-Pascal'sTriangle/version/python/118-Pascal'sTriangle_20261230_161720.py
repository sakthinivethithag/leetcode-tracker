# Last updated: 12/30/2026, 4:17:20 PM
1class Solution(object):
2    def generate(self, numRows):
3        
4        result = []
5
6        for i in range(numRows):
7            row = [1] * (i + 1)
8
9            for j in range(1, i):
10                row[j] = result[i - 1][j - 1] + result[i - 1][j]
11
12            result.append(row)
13
14        return result
15
16
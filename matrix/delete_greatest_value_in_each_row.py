
from typing import List


class Solution:
    def deleteGreatestValue(self, grid: List[List[int]]) -> int:
        for row in grid:
            row.sort()

        ans = 0
        cols = len(grid[0])

        for col in range(cols):
            best = 0
            for row in grid:
                if row[col] > best:
                    best = row[col]
            ans += best

        return ans

from typing import List


class Solution:
    def maxFrequencyElements(self, nums: List[int]) -> int:
        freq = {}
        for x in nums:
            freq[x] = freq.get(x, 0) + 1

        max_f = max(freq.values())
        total = 0

        for v in freq.values():
            if v == max_f:
                total += v

        return total
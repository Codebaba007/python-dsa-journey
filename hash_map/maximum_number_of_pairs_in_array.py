from collections import Counter
from typing import List


class Solution:
    def numberOfPairs(self, nums: List[int]) -> List[int]:
        frequencies = Counter(nums)

        pairs = sum(count // 2 for count in frequencies.values())
        leftovers = sum(count % 2 for count in frequencies.values())

        return [pairs, leftovers]

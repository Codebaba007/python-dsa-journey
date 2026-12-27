from typing import List


class Solution:
    def numIdenticalPairs(self, nums: List[int]) -> int:
        frequency = {}
        good_pairs = 0

        for num in nums:
            good_pairs += frequency.get(num, 0)
            frequency[num] = frequency.get(num, 0) + 1

        return good_pairs

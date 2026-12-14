
from typing import List


class Solution:
    def sumOddLengthSubarrays(self, arr: List[int]) -> int:
        n = len(arr)
        total = 0

        for i, num in enumerate(arr):
            left = i + 1
            right = n - i

            total_subarrays = left * right
            odd_subarrays = (total_subarrays + 1) // 2

            total += num * odd_subarrays

        return total

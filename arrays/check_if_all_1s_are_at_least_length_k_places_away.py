from typing import List


class Solution:
    def kLengthApart(self, nums: List[int], k: int) -> bool:
        previous_one = -1

        for i, num in enumerate(nums):
            if num == 1:
                if previous_one != -1 and i - previous_one <= k:
                    return False

                previous_one = i

        return True

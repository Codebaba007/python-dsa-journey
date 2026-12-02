
from typing import List


class Solution:
    def leftRightDifference(self, nums: List[int]) -> List[int]:
        right = sum(nums)
        left = 0
        ans = []

        for x in nums:
            right -= x
            ans.append(abs(left - right))
            left += x

        return ans
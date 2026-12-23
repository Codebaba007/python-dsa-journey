from typing import List


class Solution:
    def distinctDifferenceArray(self, nums: List[int]) -> List[int]:
        n = len(nums)

        suffix = [0] * n
        seen = set()
        count = 0

        for i in range(n - 1, -1, -1):
            suffix[i] = count
            if nums[i] not in seen:
                seen.add(nums[i])
                count += 1

        result = []
        seen.clear()
        prefix_count = 0

        for i in range(n):
            if nums[i] not in seen:
                seen.add(nums[i])
                prefix_count += 1

            result.append(prefix_count - suffix[i])

        return result

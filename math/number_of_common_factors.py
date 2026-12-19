class Solution:
    def commonFactors(self, a: int, b: int) -> int:
        count = 0

        for num in range(1, min(a, b) + 1):
            if a % num == 0 and b % num == 0:
                count += 1

        return count


from collections import Counter


class Solution:
    def maxNumberOfBalloons(self, text: str) -> int:
        frequency = Counter(text)

        return min(
            frequency["b"],
            frequency["a"],
            frequency["l"] // 2,
            frequency["o"] // 2,
            frequency["n"]
        )

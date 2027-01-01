from collections import Counter


class Solution:
    def areOccurrencesEqual(self, s: str) -> bool:
        frequency = Counter(s)

        return len(set(frequency.values())) == 1

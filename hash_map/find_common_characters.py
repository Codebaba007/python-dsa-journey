from typing import List
from collections import Counter


class Solution:
    def commonChars(self, words: List[str]) -> List[str]:
        common = Counter(words[0])

        for word in words[1:]:
            current = Counter(word)
            common &= current

        result = []

        for char, frequency in common.items():
            result.extend([char] * frequency)

        return result

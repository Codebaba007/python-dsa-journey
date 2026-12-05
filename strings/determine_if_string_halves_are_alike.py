class Solution:
    def halvesAreAlike(self, s: str) -> bool:
        vowels = set("aeiouAEIOU")
        mid = len(s) // 2

        first_half = s[:mid]
        second_half = s[mid:]

        first_count = 0
        second_count = 0

        for char in first_half:
            if char in vowels:
                first_count += 1

        for char in second_half:
            if char in vowels:
                second_count += 1

        return first_count == second_count

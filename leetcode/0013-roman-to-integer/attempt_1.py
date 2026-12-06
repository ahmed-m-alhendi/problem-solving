# Attempt 1: list every subtractive pair, remove them, then add the rest
# Result: Accepted
# Why I replaced it: it hard-codes six special cases instead of using one rule

class Solution:
    def romanToInt(self, s: str) -> int:
        CONS = {
            "I": 1, "V": 5, "X": 10, "L": 50, "C": 100, "D": 500, "M": 1000,
            "IV": 4, "IX": 9, "XL": 40, "XC": 90, "CD": 400, "CM": 900,
        }
        output = 0
        for strt in ["IV", "IX", "XL", "XC", "CD", "CM"]:
            if strt in s:
                output += CONS[strt]
                s = s.replace(strt, "")
        for char in s:
            output += CONS[char]
        return output

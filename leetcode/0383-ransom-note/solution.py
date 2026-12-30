class Solution:
    def canConstruct(self, ransomNote: str, magazine: str) -> bool:
        groups = {}  # letter -> how many are left in the magazine
        for letter in magazine:
            if letter not in groups:
                groups[letter] = 0
            groups[letter] += 1

        for letter in ransomNote:
            if letter not in groups:
                return False
            if groups[letter] == 0:  # it was there, but all of them are used
                return False
            groups[letter] -= 1
        return True

# Attempt 1: count the letters of s, subtract the letters of t, then check the sum
# Result: Wrong Answer for s = "aab", t = "abb" (returns True)
# Why: the counts are {a: 1, b: -1}, and their sum is 0.
# With equal lengths the sum is always 0, so I have to check every count.

class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) == len(t):
            if set(s) == set(t):
                matchings = {}
                for char in s:
                    if char in matchings.keys():
                        matchings[char] += 1
                    else:
                        matchings[char] = 1
                for char in t:
                    matchings[char] -= 1
                if sum(matchings.values()) == 0:
                    return True
                else:
                    return False
            else:
                return False

        return False

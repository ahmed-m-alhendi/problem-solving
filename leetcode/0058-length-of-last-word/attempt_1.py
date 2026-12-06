# Attempt 1: split on " " and walk backwards past empty strings
# Result: Accepted
# Why I replaced it: split() with no argument already drops the empty strings

class Solution:
    def lengthOfLastWord(self, s: str) -> int:
        list_of_strings = s.split(" ")
        for i in range(len(list_of_strings) - 1, -1, -1):
            if list_of_strings[i] != "":
                return len(list_of_strings[i])

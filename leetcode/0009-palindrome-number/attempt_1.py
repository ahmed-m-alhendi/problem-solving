# Attempt 1: compare the string with its reverse
# Result: Accepted
# Why I kept looking: it works, but I wanted to solve it without converting to a string

class Solution:
    def isPalindrome(self, x: int) -> bool:
        str_int = str(x)
        if str_int == str_int[::-1]:
            return True
        else:
            return False

# Attempt 1: join the digits into an int, add 1, split back into digits
# Result: Accepted
# Why I replaced it: the problem is about adding digit by digit ("large integer")

class Solution:
    def plusOne(self, digits: list[int]) -> list[int]:
        num = int("".join(str(digit) for digit in digits)) + 1
        return [int(digit) for digit in str(num)]

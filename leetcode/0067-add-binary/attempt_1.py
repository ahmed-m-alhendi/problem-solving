# Attempt 1: convert to int, add, convert back
# Result: Accepted
# Why I wrote a second version: to practice the actual binary addition with a carry

class Solution:
    def addBinary(self, a: str, b: str) -> str:
        binarySum = int(a, 2) + int(b, 2)
        return bin(binarySum)[2:]

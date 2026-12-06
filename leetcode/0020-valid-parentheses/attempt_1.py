# Attempt 1: push opening brackets, look up the matching opener for each closer
# Result: Accepted
# Why I kept a second version: pushing the expected closer makes the check simpler

class Solution:
    def isValid(self, s: str) -> bool:
        pairs = {")": "(", "]": "[", "}": "{"}
        stack = []
        for char in s:
            if char in pairs.values():
                stack.append(char)
            else:
                if not stack:
                    return False
                elif stack[-1] == pairs[char]:
                    stack.pop()
                else:
                    return False
        if not stack:
            return True
        return False

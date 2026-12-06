class Solution:
    def isValid(self, s: str) -> bool:
        pairs = {"(": ")", "[": "]", "{": "}"}
        stack = []
        for char in s:
            if char in pairs:
                stack.append(pairs[char])  # the closer I expect
            else:
                if not stack or stack[-1] != char:
                    return False
                stack.pop()
        return not stack

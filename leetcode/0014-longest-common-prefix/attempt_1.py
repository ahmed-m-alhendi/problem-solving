# Attempt 1: build the prefix one character at a time with a flag
# Result: Accepted
# Why I replaced it: the flag, index and list are not needed; a slice does the same job

class Solution:
    def longestCommonPrefix(self, strs: list[str]) -> str:
        common_prefix = []
        min_string = min(strs, key=len)
        is_match = True
        index = 0
        for i in range(len(min(strs, key=len))):
            for string in strs:
                if string[i] == min_string[i]:
                    continue
                else:
                    is_match = False
            if is_match:
                common_prefix.append(string[index])
                index += 1
            else:
                return "".join(common_prefix)
        return "".join(common_prefix)

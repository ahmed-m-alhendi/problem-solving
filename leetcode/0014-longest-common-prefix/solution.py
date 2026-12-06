class Solution:
    def longestCommonPrefix(self, strs: list[str]) -> str:
        min_string = min(strs, key=len)
        for i in range(len(min_string)):
            for string in strs:
                if string[i] != min_string[i]:
                    return min_string[:i]
        return min_string

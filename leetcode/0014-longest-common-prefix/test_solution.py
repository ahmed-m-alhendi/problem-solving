from solution import Solution


def test_examples():
    assert Solution().longestCommonPrefix(["flower", "flow", "flight"]) == "fl"
    assert Solution().longestCommonPrefix(["dog", "racecar", "car"]) == ""


def test_one_string():
    assert Solution().longestCommonPrefix(["alone"]) == "alone"


def test_empty_string_in_list():
    assert Solution().longestCommonPrefix(["", "abc"]) == ""


def test_all_same():
    assert Solution().longestCommonPrefix(["ab", "ab", "ab"]) == "ab"

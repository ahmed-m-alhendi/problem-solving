from solution import Solution


def test_examples():
    assert Solution().strStr("sadbutsad", "sad") == 0
    assert Solution().strStr("leetcode", "leeto") == -1


def test_match_at_end():
    assert Solution().strStr("hello", "llo") == 2


def test_needle_longer_than_haystack():
    assert Solution().strStr("a", "abc") == -1

from solution import Solution


def test_examples():
    assert Solution().isAnagram("anagram", "nagaram") is True
    assert Solution().isAnagram("rat", "car") is False


def test_same_letters_different_counts():
    # broke attempt 1: the counts are +1 and -1, so their sum is 0
    assert Solution().isAnagram("aab", "abb") is False


def test_different_lengths():
    assert Solution().isAnagram("a", "ab") is False


def test_one_letter():
    assert Solution().isAnagram("a", "a") is True
    assert Solution().isAnagram("a", "b") is False


def test_large_input():
    assert Solution().isAnagram("ab" * 25_000, "ba" * 25_000) is True

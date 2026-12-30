from solution import Solution


def test_examples():
    assert Solution().canConstruct("a", "b") is False
    assert Solution().canConstruct("aa", "ab") is False
    assert Solution().canConstruct("aa", "aab") is True


def test_counterexample_for_the_sort_and_slice_idea():
    # sorted magazine "aac" sliced to 2 letters is "aa", not "ac"
    assert Solution().canConstruct("ac", "aac") is True


def test_order_does_not_matter():
    assert Solution().canConstruct("abc", "cba") is True


def test_note_longer_than_magazine():
    assert Solution().canConstruct("aaa", "aa") is False


def test_large_input():
    assert Solution().canConstruct("ab" * 50_000, "ba" * 50_000) is True
    assert Solution().canConstruct("a" * 100_000, "a" * 99_999 + "b") is False

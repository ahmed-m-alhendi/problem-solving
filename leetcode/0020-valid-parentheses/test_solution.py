from solution import Solution


def test_examples():
    assert Solution().isValid("()") is True
    assert Solution().isValid("()[]{}") is True
    assert Solution().isValid("(]") is False


def test_nested():
    assert Solution().isValid("{[()]}") is True
    assert Solution().isValid("([)]") is False


def test_closer_with_empty_stack():
    assert Solution().isValid("]") is False


def test_unclosed_opener():
    assert Solution().isValid("((") is False

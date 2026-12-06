from solution import Solution


def test_examples():
    assert Solution().isPalindrome(121) is True
    assert Solution().isPalindrome(-121) is False
    assert Solution().isPalindrome(10) is False


def test_zero_and_single_digit():
    assert Solution().isPalindrome(0) is True
    assert Solution().isPalindrome(7) is True


def test_large():
    assert Solution().isPalindrome(1234554321) is True

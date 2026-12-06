from solution import Solution


def test_examples():
    assert Solution().mySqrt(4) == 2
    assert Solution().mySqrt(8) == 2


def test_small():
    assert Solution().mySqrt(0) == 0
    assert Solution().mySqrt(1) == 1
    assert Solution().mySqrt(2) == 1


def test_large():
    assert Solution().mySqrt(2147395599) == 46339

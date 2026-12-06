from solution import Solution


def test_examples():
    assert Solution().addBinary("11", "1") == "100"
    assert Solution().addBinary("1010", "1011") == "10101"


def test_zeros():
    assert Solution().addBinary("0", "0") == "0"


def test_different_lengths():
    assert Solution().addBinary("1", "111") == "1000"

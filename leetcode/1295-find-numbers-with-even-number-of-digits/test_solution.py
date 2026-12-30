from solution import Solution


def test_examples():
    assert Solution().findNumbers([12, 345, 2, 6, 7896]) == 2
    assert Solution().findNumbers([555, 901, 482, 1771]) == 1


def test_one_number():
    assert Solution().findNumbers([1]) == 0
    assert Solution().findNumbers([10]) == 1


def test_where_the_digit_count_changes():
    assert Solution().findNumbers([9, 10, 99, 100, 999, 1000]) == 3


def test_largest_input():
    assert Solution().findNumbers([100_000] * 500) == 500  # 6 digits each

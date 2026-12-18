from solution import Solution


def test_examples():
    assert Solution().maximumWealth([[1, 2, 3], [3, 2, 1]]) == 6
    assert Solution().maximumWealth([[1, 5], [7, 3], [3, 5]]) == 10
    assert Solution().maximumWealth([[2, 8, 7], [7, 1, 3], [1, 9, 5]]) == 17


def test_one_customer_one_bank():
    assert Solution().maximumWealth([[5]]) == 5


def test_everyone_tied():
    assert Solution().maximumWealth([[1, 1], [1, 1]]) == 2


def test_richest_is_last():
    assert Solution().maximumWealth([[1], [2], [3]]) == 3


def test_largest_input():
    # 50 customers x 50 banks, every amount 100 -> 50 * 100 = 5000
    assert Solution().maximumWealth([[100] * 50 for _ in range(50)]) == 5000

from solution import Solution


def test_examples():
    assert Solution().plusOne([1, 2, 3]) == [1, 2, 4]
    assert Solution().plusOne([4, 3, 2, 1]) == [4, 3, 2, 2]


def test_carry():
    assert Solution().plusOne([1, 2, 9]) == [1, 3, 0]


def test_all_nines():
    assert Solution().plusOne([9]) == [1, 0]
    assert Solution().plusOne([9, 9, 9]) == [1, 0, 0, 0]

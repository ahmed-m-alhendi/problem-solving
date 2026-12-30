from solution import Solution


def test_examples():
    assert Solution().twoSum([2, 7, 11, 15], 9) == [0, 1]


def test_does_not_use_the_same_element_twice():
    # 3 + 3 = 6, but there is only one 3
    assert Solution().twoSum([3, 2, 4], 6) == [1, 2]


def test_same_value_at_two_indexes():
    assert Solution().twoSum([3, 3], 6) == [0, 1]


def test_negative_numbers():
    assert Solution().twoSum([-1, -2, -3, -4], -7) == [2, 3]


def test_large_input():
    nums = [0] * 9_998 + [1, 2]
    assert Solution().twoSum(nums, 3) == [9_998, 9_999]

from solution import Solution


def test_examples():
    assert Solution().containsDuplicate([1, 2, 3, 1]) is True
    assert Solution().containsDuplicate([1, 2, 3, 4]) is False
    assert Solution().containsDuplicate([1, 1, 1, 3, 3, 4, 3, 2, 4, 2]) is True


def test_one_element():
    assert Solution().containsDuplicate([1]) is False


def test_large_input():
    nums = list(range(100_000))
    assert Solution().containsDuplicate(nums) is False
    assert Solution().containsDuplicate(nums[:-1] + [0]) is True

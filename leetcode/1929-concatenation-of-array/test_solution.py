from solution import Solution


def test_examples():
    assert Solution().getConcatenation([1, 2, 1]) == [1, 2, 1, 1, 2, 1]
    assert Solution().getConcatenation([1, 3, 2, 1]) == [1, 3, 2, 1, 1, 3, 2, 1]


def test_single_element():
    assert Solution().getConcatenation([7]) == [7, 7]


def test_input_is_not_changed():
    nums = [4, 5]
    Solution().getConcatenation(nums)
    assert nums == [4, 5]


def test_same_as_list_times_two():
    nums = list(range(1000))
    assert Solution().getConcatenation(nums) == nums * 2

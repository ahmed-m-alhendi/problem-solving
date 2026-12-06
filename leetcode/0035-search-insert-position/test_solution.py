from solution import Solution


def test_found():
    assert Solution().searchInsert([1, 3, 5, 6], 5) == 2


def test_insert_middle():
    assert Solution().searchInsert([1, 3, 5, 6], 2) == 1


def test_insert_end():
    assert Solution().searchInsert([1, 3, 5, 6], 7) == 4


def test_insert_start():
    assert Solution().searchInsert([1, 3, 5, 6], 0) == 0


def test_single_element():
    assert Solution().searchInsert([1], 1) == 0
    assert Solution().searchInsert([1], 2) == 1

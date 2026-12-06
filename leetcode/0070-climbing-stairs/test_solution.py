from solution import Solution


def test_small():
    assert Solution().climbStairs(1) == 1
    assert Solution().climbStairs(2) == 2
    assert Solution().climbStairs(3) == 3
    assert Solution().climbStairs(5) == 8


def test_large_input_that_caused_tle():
    assert Solution().climbStairs(44) == 1134903170

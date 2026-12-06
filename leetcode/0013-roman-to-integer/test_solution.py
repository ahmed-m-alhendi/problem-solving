from solution import Solution


def test_examples():
    assert Solution().romanToInt("III") == 3
    assert Solution().romanToInt("LVIII") == 58
    assert Solution().romanToInt("MCMXCIV") == 1994


def test_subtractive_pairs():
    assert Solution().romanToInt("IV") == 4
    assert Solution().romanToInt("IX") == 9
    assert Solution().romanToInt("MCMIV") == 1904


def test_single_letter():
    assert Solution().romanToInt("M") == 1000

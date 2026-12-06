from solution import Solution


def test_examples():
    assert Solution().lengthOfLastWord("Hello World") == 5
    assert Solution().lengthOfLastWord("   fly me   to   the moon  ") == 4
    assert Solution().lengthOfLastWord("luffy is still joyboy") == 6


def test_single_word_with_spaces():
    assert Solution().lengthOfLastWord("   a   ") == 1

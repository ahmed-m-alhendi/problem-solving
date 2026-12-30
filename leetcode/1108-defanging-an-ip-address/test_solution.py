from solution import Solution


def test_examples():
    assert Solution().defangIPaddr("1.1.1.1") == "1[.]1[.]1[.]1"
    assert Solution().defangIPaddr("255.100.50.0") == "255[.]100[.]50[.]0"


def test_longest_address():
    assert Solution().defangIPaddr("255.255.255.255") == "255[.]255[.]255[.]255"

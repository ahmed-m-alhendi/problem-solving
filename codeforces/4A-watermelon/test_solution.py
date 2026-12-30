from solution import solve


def test_sample():
    assert solve(8) == "YES"


def test_two_is_the_trap():
    assert solve(2) == "NO"


def test_smallest_yes():
    assert solve(4) == "YES"


def test_odd():
    assert solve(1) == "NO"
    assert solve(7) == "NO"


def test_largest_input():
    assert solve(100) == "YES"

from solution import Solution


def test_plain_numbers_and_return():
    # needs the else branch and the return
    assert Solution().fizzBuzz(2) == ["1", "2"]


def test_examples():
    assert Solution().fizzBuzz(3) == ["1", "2", "Fizz"]
    assert Solution().fizzBuzz(5) == ["1", "2", "Fizz", "4", "Buzz"]


def test_divisible_by_both():
    assert Solution().fizzBuzz(15)[-1] == "FizzBuzz"


def test_smallest_input():
    assert Solution().fizzBuzz(1) == ["1"]


def test_largest_input():
    result = Solution().fizzBuzz(10_000)
    assert len(result) == 10_000
    assert result[-1] == "Buzz"

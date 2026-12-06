# Problem write-up template

## Repo layout

Each source gets its own top-level folder. Each problem gets its own folder inside that.

```
problem-solving/
├── README.md                 ← progress table: problems solved by source and topic
├── LESSONS.md                ← every stuck point, from every source
├── leetcode/
│   └── 0070-climbing-stairs/
├── codeforces/
│   └── 1850A-to-my-critics/
├── hackerrank/
│   └── simple-array-sum/
├── cses/
├── advent-of-code/
│   └── 2025-day01/
└── other/                    ← course exercises, interview questions, my own problems
    └── reverse-words/
```

**Folder names:** the problem ID (if it has one), then the title in kebab-case. Pad LeetCode numbers to 4 digits (`0070`).

Inside each problem folder:

```
0070-climbing-stairs/
├── README.md         ← notes in the format below
├── solution.py       ← final working code
├── attempt_1.py      ← earlier attempts worth keeping (optional)
├── test_solution.py  ← pytest tests, including the edge cases that broke earlier attempts
└── input.txt         ← sample input, only for input/output problems (optional)
```

---

## README.md format

````markdown
# Climbing Stairs

**Source:** LeetCode 70 · **Difficulty:** Easy · **Topics:** Dynamic Programming · **Solved:** 2026-09-27
**Link:** https://leetcode.com/problems/climbing-stairs/

## Problem
Short description in my own words: input, output and limits, plus one small example.

## My first observation
What I noticed first: patterns from small inputs, ideas I tried on paper.

## Attempts

### Attempt 1: Recursion ❌ Time Limit Exceeded
```py
# short version of the code (full code in attempt_1.py)
```
**Result:** 21/45 tests passed, TLE at `n = 44`

### Attempt 2: Loop with two variables ✅
See `solution.py`.

## Where I got stuck

### 1. Time Limit Exceeded at n = 44
- **What happened:** the recursion was correct but too slow
- **Why:** it calculated the same values again and again → O(2^n)
- **How I fixed it:** kept only the previous two values and used a loop → O(n)

### 2. Why `self.climbStairs(...)`?
- **What happened:** I didn't know why I needed `self.`
- **Why:** `climbStairs` is a method of the `Solution` class, and Python passes `self` automatically
- **How I fixed it:** call it as `self.climbStairs(n - 1)` without passing `self` again

<details>
<summary>Longer explanation (optional)</summary>

Diagrams, recursion trees or step-by-step traces go here, so the main page stays short.

</details>

## Final approach
1. Step one
2. Step two

## Complexity
- **Time:** O(n)
- **Space:** O(1)

## Key idea
> One sentence I want to remember. Example: look at the **last move**, since it can only come from n-1 or n-2.
````

---

## solution.py: function style (LeetCode, interviews)

```py
class Solution:
    def climbStairs(self, n: int) -> int:
        one, two = 0, 1
        for _ in range(n):
            one, two = two, one + two
        return two
```

## solution.py: input/output style (Codeforces, HackerRank, CSES, Advent of Code)

Put the logic in a function so it can be tested, and keep the input reading separate:

```py
import sys

def solve(nums: list[int]) -> int:
    return sum(nums)

def main():
    data = sys.stdin.read().split()
    n = int(data[0])
    nums = list(map(int, data[1:1 + n]))
    print(solve(nums))

if __name__ == "__main__":
    main()
```

Run it with: `python solution.py < input.txt`

## attempt_N.py format

```py
# Attempt 1: plain recursion
# Result: Time Limit Exceeded (21/45, failed at n = 44)
# Why: recalculates the same subproblems, O(2^n)

class Solution:
    def climbStairs(self, n: int) -> int:
        if n <= 1:
            return 1
        return self.climbStairs(n - 1) + self.climbStairs(n - 2)
```

## test_solution.py format

Function style:

```py
from solution import Solution

def test_small():
    assert Solution().climbStairs(1) == 1
    assert Solution().climbStairs(2) == 2
    assert Solution().climbStairs(3) == 3

def test_large_input_that_caused_tle():
    assert Solution().climbStairs(44) == 1134903170
```

Input/output style (test `solve`, not the input reading):

```py
from solution import solve

def test_sample():
    assert solve([1, 2, 3]) == 6

def test_single_element():
    assert solve([5]) == 5
```

Run the tests from inside the problem folder with: `pytest`

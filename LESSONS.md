# Lessons — where I got stuck and how I got past it

Lessons from every source (LeetCode, Codeforces, HackerRank, courses…) go here, grouped by **kind of mistake**, not by site.
Add new lessons under the matching section, or start a new section.
Format: **What went wrong** → what fixed it. *(Source: problem)*

## Understanding the problem
- **Ignored the required complexity** → the problem asked for O(log n) on a sorted array, and I wrote a linear scan. "Sorted + O(log n)" means binary search. *(LeetCode: [0035 Search Insert Position](leetcode/0035-search-insert-position/))*
- **Missed the hint in the wording** → "large integer" means: don't convert to `int`, work digit by digit with a carry. *(LeetCode: [0066 Plus One](leetcode/0066-plus-one/))*

## Finding the idea / pattern
- **Couldn't see the recurrence** → look at the **last move**: where could I have come from just before this? *(LeetCode: [0070 Climbing Stairs](leetcode/0070-climbing-stairs/))*
- **Pattern-finding:** write the answers for n = 1, 2, 3, 4, 5 and look for a sequence (for example Fibonacci). *(LeetCode: [0070 Climbing Stairs](leetcode/0070-climbing-stairs/))*
- **Listed every special case by hand** → ask "what general rule produces all of these cases?" (smaller Roman value before a larger one is subtracted). *(LeetCode: [0013 Roman to Integer](leetcode/0013-roman-to-integer/))*
- **Too many cases for different tree shapes** → find one rule that works at every node, plus a base case. *(LeetCode: [0094 Binary Tree Inorder Traversal](leetcode/0094-binary-tree-inorder-traversal/))*
- **Used a traversal list to compare trees** → a list of values loses the structure. Compare corresponding nodes of both trees at the same time. *(LeetCode: [0100 Same Tree](leetcode/0100-same-tree/), [0101 Symmetric Tree](leetcode/0101-symmetric-tree/))*
- **Reached for a familiar tool before defining the property** → write down what the word means first ("symmetric" = left and right are mirrors), then turn the definition into code. *(LeetCode: [0101 Symmetric Tree](leetcode/0101-symmetric-tree/))*
- **Function only takes one node but I need to compare two** → write a helper that takes two arguments, like `mirror(left, right)`. *(LeetCode: [0101 Symmetric Tree](leetcode/0101-symmetric-tree/))*
- **✅ Rejected an idea before coding it** → I wanted to sort both strings and slice the magazine, but I tested it in my head: `"aac"` gives `"aa"`, not `"ac"`. Look for a small input that breaks the idea before writing code. *(LeetCode: [0383 Ransom Note](leetcode/0383-ransom-note/))*

## Too slow (time limits)
- **Recursion was correct but hit Time Limit Exceeded** → it repeated the same work. Keep only the values you still need and use a loop. *(LeetCode: [0070 Climbing Stairs](leetcode/0070-climbing-stairs/))*

## Complexity
- **Thought a one-line list build was O(1)** → `[x] * n` and `nums * 2` must write every item, so they cost O(n) time and O(n) space. Count the work Python does, not the lines of code. *(LeetCode: [1929 Concatenation of Array](leetcode/1929-concatenation-of-array/))*
- **O(4n) or O(n)?** → drop constants: Big-O is about how the cost grows. Double `n` and `4n` doubles too, so it's O(n). *(LeetCode: [1929 Concatenation of Array](leetcode/1929-concatenation-of-array/))*
- **Said "O(n)" when the problem has two sizes** → name every size first (`m` rows, `n` columns). A loop over `m` rows with `sum(row)` inside is nested work, so it's O(m·n), not O(n). Built-ins like `sum`, `max` and `in` hide a loop. I did it again with two strings: loops one after the other add, so it's O(m + n). *(LeetCode: [1672 Richest Customer Wealth](leetcode/1672-richest-customer-wealth/), [0383 Ransom Note](leetcode/0383-ransom-note/))*
- **Stored every value just to take the max** → keep one "best so far" variable and update it: O(1) space instead of O(m). *(LeetCode: [1672 Richest Customer Wealth](leetcode/1672-richest-customer-wealth/))*
- **Thought searching in a set is O(n)** → a set jumps to the value using its hash, so `x in my_set` is O(1) on average. Only `x in my_list` checks items one by one. *(LeetCode: [0217 Contains Duplicate](leetcode/0217-contains-duplicate/))*
- **Said "O(1) space because we don't store anything"** → O(1) means the memory doesn't grow with the input. A few variables like `i` and `j` are fine. *(LeetCode: [0001 Two Sum](leetcode/0001-two-sum/))*
- **Gave the time but forgot the space, and missed the loop inside `str(num)`** → always give both. A hidden loop can be dropped only when the limits keep it small (here at most 6 digits). *(LeetCode: [1295 Find Numbers with Even Number of Digits](leetcode/1295-find-numbers-with-even-number-of-digits/))*
- **Said a letter count takes O(length of the text)** → the dictionary stores *different* letters, so it has at most 26 keys for lowercase English: O(1) space. *(LeetCode: [0383 Ransom Note](leetcode/0383-ransom-note/))*

## Base cases & edge cases
- **Base case `n == 0`**: there is 1 way to be at step 0 (take no steps), not 0 ways. *(LeetCode: [0070 Climbing Stairs](leetcode/0070-climbing-stairs/))*
- **Used `node.val == 0` to mean "no node"** → `0` is a real value. An empty spot is `node is None`. *(LeetCode: [0094 Binary Tree Inorder Traversal](leetcode/0094-binary-tree-inorder-traversal/))*
- **`AttributeError: 'NoneType' object has no attribute 'val'`** → I checked "both None" but not "exactly one is None" before reading `.val`. Handle every None case before touching attributes. *(LeetCode: [0100 Same Tree](leetcode/0100-same-tree/))*
- **Wondered if leaves need their own case** → no: `None → 0` already makes a leaf return `1 + max(0, 0) = 1`. *(LeetCode: [0104 Maximum Depth of Binary Tree](leetcode/0104-maximum-depth-of-binary-tree/))*
- **Returned an index instead of a count** → `p` was the index of the last unique value, so the count is `p + 1`. *(LeetCode: [0026 Remove Duplicates from Sorted Array](leetcode/0026-remove-duplicates-from-sorted-array/))*

## Hashing (dict and set)
- **Checked that the counts sum to 0** → `+1` and `-1` cancel out, so `"aab"` and `"abb"` looked like anagrams. Check every count, not the sum. *(LeetCode: [0242 Valid Anagram](leetcode/0242-valid-anagram/))*

## Linked lists
- **First node of the result is a special case** → start with a `dummy` node, build after it, return `dummy.next`. When one list runs out, attach the rest of the other in one step. *(LeetCode: [0021 Merge Two Sorted Lists](leetcode/0021-merge-two-sorted-lists/))*

## Stack
- **Looked up the matching opener for every closer** → push the expected closing bracket instead, so checking is one comparison with `stack[-1]`. *(LeetCode: [0020 Valid Parentheses](leetcode/0020-valid-parentheses/))*

## Binary search
- **Which pointer is the answer when the target isn't found?** → `left` is the insert position; `right` is the largest value that still fits the condition (like `mid * mid <= x`). *(LeetCode: [0035 Search Insert Position](leetcode/0035-search-insert-position/), [0069 Sqrt(x)](leetcode/0069-sqrtx/))*

## Python
- **`self` in methods**: call `self.method(x)`, not `self.method(self, x)`, because Python passes `self` automatically. *(LeetCode: [0070 Climbing Stairs](leetcode/0070-climbing-stairs/))*
- **`range` never includes `stop`** → to loop backwards down to index 0 use `range(len(x) - 1, -1, -1)`. *(LeetCode: [0058 Length of Last Word](leetcode/0058-length-of-last-word/))*
- **`split(" ")` gave empty strings** → `split()` with no argument handles repeated, leading and trailing spaces. *(LeetCode: [0058 Length of Last Word](leetcode/0058-length-of-last-word/))*
- **Getting digits without a string** → `x % 10` is the last digit, `x //= 10` removes it. *(LeetCode: [0009 Palindrome Number](leetcode/0009-palindrome-number/))*
- **Built the answer by hand** → a slice like `min_string[:i]` can return it directly. *(LeetCode: [0014 Longest Common Prefix](leetcode/0014-longest-common-prefix/))*
- **`if cond: return True / return False`** → `return cond` does the same thing. I did it again with `return False if a == b else True`, which is just `return a != b`. *(LeetCode: [0100 Same Tree](leetcode/0100-same-tree/), [0217 Contains Duplicate](leetcode/0217-contains-duplicate/))*
- **Called `sum(row)` twice in one `if`** → save it once in a variable (`wealth = sum(row)`), then compare and assign. *(LeetCode: [1672 Richest Customer Wealth](leetcode/1672-richest-customer-wealth/))*
- **Wrote `len(word - 2)`** → Python works out the inside of the parentheses first, and text minus a number is a `TypeError`. Get the length first: `len(word) - 2`. *(Codeforces: 71A Way Too Long Words, not finished)*
- **`if key in d: d[key] += 1 / else: d[key] = 1`** → `d[key] = d.get(key, 0) + 1` does the same thing, and `Counter` does the whole count. *(LeetCode: [0242 Valid Anagram](leetcode/0242-valid-anagram/))*

## Reading input / output
- *(nothing yet: lessons from Codeforces/HackerRank-style problems go here)*

## Understanding my own variables
- **Confused what `one`/`two` meant**: they hold the *number of ways*, not step numbers. Write down what each variable represents. *(LeetCode: [0070 Climbing Stairs](leetcode/0070-climbing-stairs/))*

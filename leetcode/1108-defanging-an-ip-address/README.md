# Defanging an IP Address

**Source:** LeetCode 1108 · **Difficulty:** Easy · **Topics:** String · **Solved:** 2026-12-25
**Link:** https://leetcode.com/problems/defanging-an-ip-address/

## Problem
I get a valid IPv4 address as a string and return it with every `.` replaced by `[.]`. Example: `"1.1.1.1" → "1[.]1[.]1[.]1"`.

## My first observation
Only the dots change, so this is a find-and-replace on a string.

## Attempts

### Attempt 1: `replace` ✅
See `solution.py`.

## Where I got stuck
I didn't get stuck on this one.

## Final approach
1. Return `address.replace(".", "[.]")`.

Strings in Python can't be changed, so `replace` builds a **new** string and leaves the old one as it is.

## Complexity
- **Time:** O(n), because `replace` reads every character
- **Space:** O(n) for the new string

## Key idea
> `text.replace(old, new)` changes every match, and it returns a new string.

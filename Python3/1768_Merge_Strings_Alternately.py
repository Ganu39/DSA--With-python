"""
Problem: Merge Strings Alternately (LeetCode #1768)
URL: https://leetcode.com/problems/merge-strings-alternately/
Difficulty: Easy
Topic: Two Pointers & Strings

Approach:
- Use two pointers `i` and `j` initialized to 0 for strings `a` and `b`.
- Use a list `c` to collect characters alternatively while both indices are within bounds.
- Append any remaining characters from `a` or `b` with subsequent while loops.
- Join the list into a single string with `''.join(c)`.

Complexity:
- Time: O(n + m) — where n = len(a) and m = len(b), iterating through both strings once.
- Space: O(n + m) — to store the combined characters in the list and result string.
"""

class Solution:
    def mergeAlternately(self, a: str, b: str) -> str:
        c = []
        i = j = 0

        while i < len(a) and j < len(b):
            c.append(a[i])
            c.append(b[j])
            i += 1
            j += 1

        while i < len(a):
            c.append(a[i])
            i += 1

        while j < len(b):
            c.append(b[j])
            j += 1

        return ''.join(c)

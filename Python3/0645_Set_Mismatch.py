"""
Problem: Set Mismatch (LeetCode #645)
URL: https://leetcode.com/problems/set-mismatch/
Difficulty: Easy
Topic: Arrays & Hash Set

Approach:
- Use a hash set `seen` to identify the duplicate number during the first pass.
  When an element is already in `seen`, it is our `duplicate`.
- In the second pass from 1 to n (inclusive), check which integer is missing from `seen`.
  That integer is our `missing` number.
- Return `[duplicate, missing]`.

Complexity:
- Time: O(n) — two linear scans of size n with O(1) set operations.
- Space: O(n) — set stores up to n elements.
"""

from typing import List


class Solution:
    def findErrorNums(self, nums: List[int]) -> List[int]:
        seen = set()
        duplicate = 0

        for num in nums:
            if num in seen:
                duplicate = num
            seen.add(num)

        missing = 0
        for i in range(1, len(nums) + 1):
            if i not in seen:
                missing = i

        return [duplicate, missing]

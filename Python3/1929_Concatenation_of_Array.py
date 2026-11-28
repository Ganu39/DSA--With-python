"""
Problem: Concatenation of Array (LeetCode #1929)
URL: https://leetcode.com/problems/concatenation-of-array/
Difficulty: Easy
Topic: Arrays

Approach:
- Given an integer array `nums` of length n, create an array of length 2n where ans[i] == nums[i] and ans[i + n] == nums[i].
- In Python, we can directly concatenate the list with itself: `nums + nums`.
- Alternatively, allocate an array of size 2n and copy elements across both halves.

Complexity:
- Time: O(n) — linear scan to copy elements.
- Space: O(n) — allocating the output list of size 2n.
"""

from typing import List


class Solution:
    def getConcatenation(self, nums: List[int]) -> List[int]:
        # Idiomatic Python list concatenation
        return nums + nums

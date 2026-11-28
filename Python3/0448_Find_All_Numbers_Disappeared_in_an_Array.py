"""
Problem: Find All Numbers Disappeared in an Array (LeetCode #448)
URL: https://leetcode.com/problems/find-all-numbers-disappeared-in-an-array/
Difficulty: Easy
Topic: Arrays & Hash Set

Approach:
- Convert the input list `nums` into a set `seen` for O(1) membership lookup.
- Iterate through the expected range 1 to n (inclusive).
- If any number `i` is not in `seen`, append it to the `result` list.

Complexity:
- Time: O(n) — converting to set takes O(n), and iterating from 1 to n takes O(n) with O(1) lookups.
- Space: O(n) — set stores up to n elements.
"""

from typing import List


class Solution:
    def findDisappearedNumbers(self, nums: List[int]) -> List[int]:
        seen = set(nums)
        result = []

        for i in range(1, len(nums) + 1):
            if i not in seen:
                result.append(i)

        return result

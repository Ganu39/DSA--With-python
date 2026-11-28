"""
Problem: Contains Duplicate (LeetCode #217)
URL: https://leetcode.com/problems/contains-duplicate/
Difficulty: Easy
Topic: Arrays & Hash Set

Approach:
- Convert the list `nums` into a set `s` of unique elements.
- If `len(nums) != len(s)`, then at least one duplicate element was discarded.
- Return `True` if lengths differ, else `False`.

Complexity:
- Time: O(n) — building a set from a list of n elements takes O(n) time.
- Space: O(n) — set stores up to n elements.
"""

from typing import List


class Solution:
    def containsDuplicate(self, nums: List[int]) -> bool:
        s = set(nums)
        if len(nums) != len(s):
            return True
        else:
            return False

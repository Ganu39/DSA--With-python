"""
Problem: Two Sum II - Input Array Is Sorted (LeetCode #167)
URL: https://leetcode.com/problems/two-sum-ii-input-array-is-sorted/
Difficulty: Medium
Topic: Hash Map / Two Pointers

Approach:
- Use a hash map `preMap` storing value -> index.
- For each number `n`, check if `target - n` exists in `preMap`.
- If found, return 1-based indices `[preMap[diff] + 1, i + 1]`.
- Otherwise, store `preMap[n] = i`.

Complexity:
- Time: O(n) — single pass with O(1) hash map operations.
- Space: O(n) — storing seen values in `preMap`.
"""

from typing import List


class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        preMap = {}
        for i, n in enumerate(numbers):
            diff = target - n
            if diff in preMap:
                return [preMap[diff] + 1, i + 1]
            preMap[n] = i
        return []

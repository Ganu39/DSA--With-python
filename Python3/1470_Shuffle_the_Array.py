"""
Problem: Shuffle the Array (LeetCode #1470)
URL: https://leetcode.com/problems/shuffle-the-array/
Difficulty: Easy
Topic: Arrays

Approach:
- Given an array of 2n elements: [x1, x2, ..., xn, y1, y2, ..., yn].
- Iterate through index i from 0 to n - 1.
- In each step, append nums[i] (xi) followed by nums[i + n] (yi) into `result`.
- Return `result`.

Complexity:
- Time: O(n) — single loop of n iterations.
- Space: O(n) — for the output list of 2n elements.
"""

from typing import List


class Solution:
    def shuffle(self, nums: List[int], n: int) -> List[int]:
        result = []
        for i in range(n):
            result.append(nums[i])
            result.append(nums[i + n])
        return result

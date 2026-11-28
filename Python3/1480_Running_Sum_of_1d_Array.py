"""
Problem: Running Sum of 1d Array (LeetCode #1480)
URL: https://leetcode.com/problems/running-sum-of-1d-array/
Difficulty: Easy
Topic: Arrays & Prefix Sum

Approach:
- Maintain a running accumulator `sum` initialized to 0.
- Create an array `psum` of the same length as `nums`.
- Iterate through each element, adding `nums[i]` to `sum` and setting `psum[i] = sum`.
- Return `psum`.

Complexity:
- Time: O(n) — single pass through the array.
- Space: O(n) — array created to hold running sums.
"""

from typing import List


class Solution:
    def runningSum(self, nums: List[int]) -> List[int]:
        sum = 0
        psum = [0 for i in range(len(nums))]
        for i in range(len(nums)):
            sum = sum + nums[i]
            psum[i] = sum
        return psum

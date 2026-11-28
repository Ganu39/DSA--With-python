"""
Problem: Max Consecutive Ones (LeetCode #485)
URL: https://leetcode.com/problems/max-consecutive-ones/
Difficulty: Easy
Topic: Arrays

Approach:
- Maintain two variables: `count` (current streak of 1s) and `max_count` (longest streak seen).
- Iterate through each number in `nums`:
  - If `num == 1`, increment `count` and update `max_count = max(max_count, count)`.
  - If `num == 0`, reset `count = 0`.
- Return `max_count`.

Complexity:
- Time: O(n) — single pass through the array.
- Space: O(1) — constant extra space.
"""

class Solution(object):
    def findMaxConsecutiveOnes(self, nums):
        count = 0
        max_count = 0
        
        for num in nums:
            if num == 1:
                count += 1
                max_count = max(max_count, count)
            else:
                count = 0
                
        return max_count

"""
Problem: 3Sum (LeetCode #15)
URL: https://leetcode.com/problems/3sum/
Difficulty: Medium
Topic: Two Pointers & Sorting

Approach:
- Sort the array first to enable the two-pointer technique.
- Iterate through `nums` with index `i`. If `nums[i] == nums[i-1]`, skip to avoid duplicate triplets.
- For each `i`, use two pointers: `left = i + 1` and `right = len(nums) - 1`.
- If `total == 0`, record the triplet and move both pointers, skipping duplicate values.
- If `total < 0`, increase `left` to get a larger sum.
- If `total > 0`, decrease `right` to get a smaller sum.

Complexity:
- Time: O(n^2) — sorting takes O(n log n), and the outer loop with two-pointer scan takes O(n^2).
- Space: O(1) or O(n) — depending on the sorting implementation, excluding the output list.
"""

from typing import List


class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        result = []

        for i in range(len(nums)):
            if i > 0 and nums[i] == nums[i-1]:
                continue

            left = i + 1
            right = len(nums) - 1

            while left < right:
                total = nums[i] + nums[left] + nums[right]

                if total == 0:
                    result.append([nums[i], nums[left], nums[right]])

                    left += 1
                    right -= 1

                    while left < right and nums[left] == nums[left-1]:
                        left += 1

                    while left < right and nums[right] == nums[right+1]:
                        right -= 1

                elif total < 0:
                    left += 1

                else:
                    right -= 1

        return result

"""
Problem: Find First and Last Position of Element in Sorted Array (LeetCode #34)
URL: https://leetcode.com/problems/find-first-and-last-position-of-element-in-sorted-array/
Difficulty: Medium
Topic: Binary Search

Approach:
- Use two separate binary search helper functions:
  1. `findFirst()`: When `nums[mid] == target`, record `mid` as potential first position and continue searching left (`right = mid - 1`).
  2. `findLast()`: When `nums[mid] == target`, record `mid` as potential last position and continue searching right (`left = mid + 1`).
- Return `[findFirst(), findLast()]`. If `target` is not found, both return `-1`.

Complexity:
- Time: O(log n) — two binary searches on a sorted array of size n.
- Space: O(1) — constant extra space.
"""

class Solution(object):
    def searchRange(self, nums, target):
        """
        :type nums: List[int]
        :type target: int
        :rtype: List[int]
        """
        def findFirst():
            left, right = 0, len(nums) - 1
            first = -1
            while left <= right:
                mid = (left + right) // 2
                if nums[mid] == target:
                    first = mid
                    right = mid - 1
                elif nums[mid] < target:
                    left = mid + 1
                else:
                    right = mid - 1
            return first

        def findLast():
            left, right = 0, len(nums) - 1
            last = -1
            while left <= right:
                mid = (left + right) // 2
                if nums[mid] == target:
                    last = mid
                    left = mid + 1
                elif nums[mid] < target:
                    left = mid + 1
                else:
                    right = mid - 1
            return last

        return [findFirst(), findLast()]

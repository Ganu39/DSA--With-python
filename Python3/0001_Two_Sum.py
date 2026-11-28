"""
Problem: Two Sum (LeetCode #1)
URL: https://leetcode.com/problems/two-sum/
Difficulty: Easy
Topic: Arrays & Hash Map

Approach:
- Use a hash map (dictionary in Python) to store numbers and their indices as we iterate.
- For each number `nums[i]`, calculate the needed `complement = target - nums[i]`.
- If the complement has already been seen, return `[seen[complement], i]`.
- Otherwise, store `nums[i]: i` in the map and continue.

Complexity:
- Time: O(n) — single pass through the array, hash map lookups are O(1) on average.
- Space: O(n) — in the worst case, we store up to n elements in the dictionary.
"""

class Solution(object):
    def twoSum(self, nums, target):
        """
        :type nums: List[int]
        :type target: int
        :rtype: List[int]
        """
        seen = {}  # value -> index
        
        for i in range(len(nums)):
            complement = target - nums[i]
            
            if complement in seen:
                return [seen[complement], i]
            
            seen[nums[i]] = i

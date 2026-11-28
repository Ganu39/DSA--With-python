"""
==============================================================
 LeetCode #1 - Two Sum
 Difficulty: Easy
 Topic: Arrays & Hashing
 Day: Day-01
==============================================================

PROBLEM:
--------
Given an array of integers 'nums' and an integer 'target',
return the INDICES of the two numbers such that they add up
to target.

You may assume exactly one solution exists.
You may NOT use the same element twice.

EXAMPLES:
---------
Example 1:
    Input:  nums = [2, 7, 11, 15], target = 9
    Output: [0, 1]
    Why:    nums[0] + nums[1] = 2 + 7 = 9

Example 2:
    Input:  nums = [3, 2, 4], target = 6
    Output: [1, 2]

Example 3:
    Input:  nums = [3, 3], target = 6
    Output: [0, 1]

CONSTRAINTS:
------------
- 2 <= nums.length <= 10^4
- -10^9 <= nums[i] <= 10^9
- -10^9 <= target <= 10^9
- Only one valid answer exists.

==============================================================
 ⚠️  ATTEMPT THE PROBLEM YOURSELF FIRST!
     Do NOT look at solutions or hints until you've tried.
     Your learning depends on struggling through it!
==============================================================

HINTS (read only if stuck for 20+ minutes):
-------------------------------------------
Hint 1: What number do you NEED to find for each element?
        It's: complement = target - current_num

Hint 2: Where can you store previously seen numbers so
        you can check if the complement exists in O(1)?

Hint 3: Python dictionaries give O(1) lookup!
        Store: seen[num] = index

==============================================================
"""

from typing import List


class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        """
        YOUR SOLUTION GOES HERE.
        
        Delete this docstring and write your own approach.
        
        Args:
            nums: List of integers
            target: Target sum
            
        Returns:
            List of two indices [i, j] where nums[i] + nums[j] == target
        """
        # ✍️ Write your solution here:
        pass


# ==============================================================
# TEST YOUR SOLUTION
# ==============================================================
if __name__ == "__main__":
    sol = Solution()
    
    # Test Case 1
    result = sol.twoSum([2, 7, 11, 15], 9)
    print(f"Test 1: {result}")  # Expected: [0, 1]
    
    # Test Case 2
    result = sol.twoSum([3, 2, 4], 6)
    print(f"Test 2: {result}")  # Expected: [1, 2]
    
    # Test Case 3
    result = sol.twoSum([3, 3], 6)
    print(f"Test 3: {result}")  # Expected: [0, 1]
    
    # Add your own test cases:
    # result = sol.twoSum([...], ...)
    # print(f"My Test: {result}")

# ==============================================================
# AFTER SOLVING — Fill this in:
# ==============================================================
# My Approach:
#   _____________________________________________
#
# Time Complexity:  O(?)
# Space Complexity: O(?)
#
# What I learned:
#   _____________________________________________
# ==============================================================

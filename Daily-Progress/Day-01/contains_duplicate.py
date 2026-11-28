"""
==============================================================
 LeetCode #217 - Contains Duplicate
 Difficulty: Easy
 Topic: Arrays & Hashing
 Day: Day-01
==============================================================

PROBLEM:
--------
Given an integer array 'nums', return True if any value
appears at least twice in the array, and return False if
every element is distinct.

EXAMPLES:
---------
Example 1:
    Input:  nums = [1, 2, 3, 1]
    Output: True
    Why:    1 appears at index 0 AND index 3

Example 2:
    Input:  nums = [1, 2, 3, 4]
    Output: False
    Why:    All elements are distinct

Example 3:
    Input:  nums = [1, 1, 1, 3, 3, 4, 3, 2, 4, 2]
    Output: True

CONSTRAINTS:
------------
- 1 <= nums.length <= 10^5
- -10^9 <= nums[i] <= 10^9

==============================================================
 ⚠️  ATTEMPT THE PROBLEM YOURSELF FIRST!
     The struggle IS the learning. Don't skip it!
==============================================================

HINTS (read only if stuck for 15+ minutes):
-------------------------------------------
Hint 1: Can you use a data structure to track numbers
        you've already seen?

Hint 2: What Python data structure gives O(1) membership
        check and doesn't allow duplicates by design?

Hint 3: Sets! — `if num in seen_set` is O(1)

BONUS CHALLENGE (after solving):
---------------------------------
- Can you solve it with sorting? What's the trade-off?
- Compare: Hash Set vs Sorting approach (time & space)

==============================================================
"""

from typing import List


class Solution:
    def containsDuplicate(self, nums: List[int]) -> bool:
        """
        YOUR SOLUTION GOES HERE.
        
        Args:
            nums: List of integers
            
        Returns:
            True if any value appears at least twice, else False
        """
        # ✍️ Write your solution here:
        pass


# ==============================================================
# TEST YOUR SOLUTION
# ==============================================================
if __name__ == "__main__":
    sol = Solution()
    
    # Test Case 1
    result = sol.containsDuplicate([1, 2, 3, 1])
    print(f"Test 1: {result}")  # Expected: True
    
    # Test Case 2
    result = sol.containsDuplicate([1, 2, 3, 4])
    print(f"Test 2: {result}")  # Expected: False
    
    # Test Case 3
    result = sol.containsDuplicate([1, 1, 1, 3, 3, 4, 3, 2, 4, 2])
    print(f"Test 3: {result}")  # Expected: True
    
    # Edge Case: Single element
    result = sol.containsDuplicate([1])
    print(f"Edge:   {result}")  # Expected: False

# ==============================================================
# AFTER SOLVING — Fill this in:
# ==============================================================
# My Approach:
#   _____________________________________________
#
# Time Complexity:  O(?)
# Space Complexity: O(?)
#
# Alternative approaches I considered:
#   _____________________________________________
#
# What I learned:
#   _____________________________________________
# ==============================================================

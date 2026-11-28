"""
Problem: Greatest Common Divisor of Strings (LeetCode #1071)
URL: https://leetcode.com/problems/greatest-common-divisor-of-strings/
Difficulty: Easy
Topic: Strings & Math

Approach:
- Identify the shorter string `smaller`.
- Test candidate prefixes of `smaller` starting from its full length down to 1.
- A prefix `candidate` is valid if repeating it can reconstruct both `str1` and `str2`.
- The first valid candidate found is the greatest common divisor.
- If none match, return `""`.

Complexity:
- Time: O(min(m, n) * (m + n)) — iterating candidate lengths up to min(m, n), string multiplication and comparison takes O(m + n).
- Space: O(m + n) — creating candidate repeated strings during validation.
"""

class Solution(object):
    def gcdOfStrings(self, str1, str2):
        """
        :type str1: str
        :type str2: str
        :rtype: str
        """
        smaller = str1 if len(str1) < len(str2) else str2
        
        for i in range(len(smaller), 0, -1):
            candidate = smaller[:i]
            
            if (str1 == candidate * (len(str1) // len(candidate)) and
                str2 == candidate * (len(str2) // len(candidate))):
                return candidate
        
        return ""

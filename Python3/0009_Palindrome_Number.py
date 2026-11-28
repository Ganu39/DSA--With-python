"""
Problem: Palindrome Number (LeetCode #9)
URL: https://leetcode.com/problems/palindrome-number/
Difficulty: Easy
Topic: Math

Approach:
- Negative numbers cannot be palindromes (e.g., -121 reversed is 121-).
- Reverse the integer mathematically by extracting digits with `x % 10`
  and building `reverse = reverse * 10 + digit`, while dividing `x //= 10`.
- Compare the reversed number with the original.

Complexity:
- Time: O(log10(n)) — roughly log10(n) digits to reverse.
- Space: O(1) — constant space used.
"""

class Solution:
    def isPalindrome(self, x: int) -> bool:
        if x < 0:
            return False

        original = x
        reverse = 0

        while x > 0:
            digit = x % 10
            reverse = reverse * 10 + digit
            x //= 10

        return original == reverse

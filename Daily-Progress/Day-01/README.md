# 📅 Day 01 — Arrays & Hashing

**Date:** _(Fill when you attempt)_
**Topic:** Arrays & Hashing
**Problems:** Two Sum · Contains Duplicate

---

## 🧠 Concepts for Today

### What is a Hash Map (Dictionary)?
A **hash map** is like a super-fast phone book. You store data as **key → value** pairs, and you can find any value in **O(1) time** (constant time — doesn't matter how big the data is!).

In Python, dictionaries ARE hash maps:
```python
phone_book = {"Alice": "9876543210", "Bob": "1234567890"}
print(phone_book["Alice"])  # O(1) lookup!
```

### Why not just use a list?
- Searching a list: O(n) — you check every element one by one 🐢
- Searching a dict: O(1) — direct memory access ⚡

### What is a Hash Set?
A **set** is like a dictionary but stores only keys (no values). Perfect for checking "have I seen this before?"

```python
seen = set()
seen.add(5)
print(5 in seen)   # True — O(1) check!
```

---

## 📌 Problem 1: Two Sum

**LeetCode:** [#1 - Two Sum](https://leetcode.com/problems/two-sum/) | 🟢 Easy

### Problem Statement
Given an array `nums` and a `target`, return the **indices** of two numbers that add up to `target`.

**Example:**
```
Input:  nums = [2, 7, 11, 15], target = 9
Output: [0, 1]
Reason: nums[0] + nums[1] = 2 + 7 = 9
```

### 🤔 Think Before Coding!

**Brute Force (Naive):**
- Check every pair → O(n²) time
- Two nested loops — works but too slow for big inputs

**Better Approach:**
- For each number, ask: "What number do I need to reach the target?"
- `complement = target - current_number`
- Check if that complement exists in a dictionary!

### Complexity
| Approach | Time | Space |
|---|---|---|
| Brute Force | O(n²) | O(1) |
| Hash Map | O(n) | O(n) |

### Your Solution File
📄 [`two_sum.py`](./two_sum.py)

---

## 📌 Problem 2: Contains Duplicate

**LeetCode:** [#217 - Contains Duplicate](https://leetcode.com/problems/contains-duplicate/) | 🟢 Easy

### Problem Statement
Given an array `nums`, return `True` if any value appears **at least twice**.

**Example:**
```
Input:  nums = [1, 2, 3, 1]
Output: True
Reason: 1 appears at index 0 and 3
```

### 🤔 Think Before Coding!

**Brute Force:** Compare every pair → O(n²)

**Better:** Use a **set** to track seen elements. If you see a number already in the set → duplicate!

### Complexity
| Approach | Time | Space |
|---|---|---|
| Brute Force | O(n²) | O(1) |
| Sorting | O(n log n) | O(1) |
| Hash Set | O(n) | O(n) |

### Your Solution File
📄 [`contains_duplicate.py`](./contains_duplicate.py)

---

## 📝 My Notes

_(Write your own observations, tricks, or "aha!" moments here after solving)_

```
Example: "I realized that for Two Sum, storing the index in the dict is crucial, not just the value!"
```

---

## ✅ Completion Checklist

- [ ] Read and understood Two Sum problem
- [ ] Attempted Two Sum without looking at hints
- [ ] Analyzed time & space complexity of my solution
- [ ] Read and understood Contains Duplicate
- [ ] Attempted Contains Duplicate
- [ ] Updated `progress.json` with status

---

**Next Up → [Day 02: Valid Anagram & Group Anagrams](../Day-02/README.md)**

# 🐍 Python DSA Master Notes & Cheat Sheet

> **Your go-to reference for DSA concepts in Python**
> Updated as you progress through the 75-problem journey.

---

## 📑 Table of Contents

1. [Python Built-ins Cheat Sheet](#python-built-ins)
2. [Arrays & Hashing](#arrays--hashing)
3. [Two Pointers](#two-pointers)
4. [Sliding Window](#sliding-window)
5. [Linked Lists](#linked-lists)
6. [Stack](#stack)
7. [Binary Search](#binary-search)
8. [Trees](#trees)
9. [Heap / Priority Queue](#heap--priority-queue)
10. [Graphs](#graphs)
11. [Backtracking](#backtracking)
12. [Dynamic Programming](#dynamic-programming)
13. [Big-O Complexity Reference](#big-o-complexity-reference)

---

## 🐍 Python Built-ins Cheat Sheet

```python
# ===== LISTS =====
lst = [3, 1, 2]
lst.append(4)          # Add to end:    O(1)
lst.pop()              # Remove from end: O(1)
lst.pop(0)             # Remove from front: O(n) ⚠️
lst.insert(0, 99)      # Insert at index: O(n)
lst.sort()             # Sort in-place: O(n log n)
sorted(lst)            # Return new sorted: O(n log n)
lst[::-1]              # Reverse: O(n)
lst.count(2)           # Count occurrences: O(n)
lst.index(2)           # First index of value: O(n)

# ===== DICT (HashMap) =====
d = {}
d['key'] = 'value'     # Insert/update: O(1) avg
d.get('key', 0)        # Get with default: O(1)
'key' in d             # Membership check: O(1)
d.keys(), d.values(), d.items()  # Views
collections.defaultdict(int)     # Auto default value
collections.Counter(lst)         # Frequency map

# ===== SET =====
s = set()
s.add(1)               # Add: O(1)
s.remove(1)            # Remove (raises if missing): O(1)
s.discard(1)           # Remove safely: O(1)
1 in s                 # Membership: O(1)
s1 & s2                # Intersection
s1 | s2                # Union
s1 - s2                # Difference

# ===== COLLECTIONS =====
from collections import deque, defaultdict, Counter, OrderedDict
q = deque()
q.append(1)            # Add right: O(1)
q.appendleft(1)        # Add left: O(1)
q.pop()                # Remove right: O(1)
q.popleft()            # Remove left: O(1)

# ===== HEAP =====
import heapq
h = []
heapq.heappush(h, 3)  # Push: O(log n)
heapq.heappop(h)       # Pop min: O(log n)
heapq.nlargest(k, lst) # K largest: O(n log k)
heapq.nsmallest(k,lst) # K smallest: O(n log k)
# Note: Python has MIN-heap by default
# For MAX-heap: push negative values → heappush(h, -val)
```

---

## 📦 Arrays & Hashing

### Core Concept
Use a **dictionary (hash map)** to store and look up values in O(1) time instead of O(n) linear search.

### Key Pattern: Frequency Counter
```python
from collections import Counter
freq = Counter(nums)   # {element: count}
```

### Key Pattern: Seen Set
```python
seen = set()
for num in nums:
    if num in seen:
        return True
    seen.add(num)
```

### Key Pattern: Prefix Sum
```python
prefix = [0] * (len(nums) + 1)
for i, num in enumerate(nums):
    prefix[i+1] = prefix[i] + num
# Sum from index i to j = prefix[j+1] - prefix[i]
```

### Complexity Tips
| Operation | List | Dict/Set |
|---|---|---|
| Search | O(n) | O(1) avg |
| Insert | O(1) end | O(1) avg |
| Delete | O(n) | O(1) avg |

---

## 🎯 Two Pointers

### Core Concept
Use **two index pointers** (left & right) that move towards each other or in the same direction, reducing O(n²) brute force to O(n).

### Pattern: Opposite Ends
```python
left, right = 0, len(arr) - 1
while left < right:
    if condition_met:
        return result
    elif need_bigger:
        left += 1
    else:
        right -= 1
```

### Pattern: Fast & Slow (Floyd's)
```python
slow = head
fast = head
while fast and fast.next:
    slow = slow.next
    fast = fast.next.next
# slow is at middle when fast reaches end
```

### When to Use
- Sorted array problems
- Palindrome checks
- Finding pairs that sum to target
- Cycle detection in linked lists

---

## 🪟 Sliding Window

### Core Concept
Maintain a **window** (subarray/substring) of variable or fixed size, sliding it across the input. Avoids re-processing elements.

### Pattern: Variable Size Window
```python
left = 0
window = {}   # or a counter
result = 0

for right in range(len(s)):
    # Expand window: add s[right]
    window[s[right]] = window.get(s[right], 0) + 1
    
    # Shrink window if invalid
    while window_is_invalid():
        window[s[left]] -= 1
        if window[s[left]] == 0:
            del window[s[left]]
        left += 1
    
    # Update result
    result = max(result, right - left + 1)
```

### Pattern: Fixed Size Window
```python
# Window of size k
for i in range(len(arr)):
    # Add arr[i] to window
    if i >= k:
        # Remove arr[i - k] from window
    # Update result
```

---

## 🔗 Linked Lists

### Core Concept
A chain of nodes where each node has `val` and `next` pointer. No random access — must traverse from head.

### Node Definition
```python
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next
```

### Pattern: Dummy Head
```python
dummy = ListNode(0)
dummy.next = head
curr = dummy
# ... operations ...
return dummy.next   # avoids edge cases on head
```

### Pattern: Reverse
```python
prev = None
curr = head
while curr:
    nxt = curr.next
    curr.next = prev
    prev = curr
    curr = nxt
return prev
```

### Pattern: Find Middle (Fast/Slow)
```python
slow = fast = head
while fast and fast.next:
    slow = slow.next
    fast = fast.next.next
# slow is now at middle
```

---

## 🗂️ Stack

### Core Concept
**LIFO** (Last In First Out). Python list works as stack. Use for: matching brackets, monotonic problems, tracking history.

```python
stack = []
stack.append(x)    # push: O(1)
stack.pop()        # pop: O(1)
stack[-1]          # peek: O(1)
```

### Pattern: Monotonic Stack (Decreasing)
```python
stack = []  # stores indices
result = [0] * len(nums)
for i in range(len(nums)):
    while stack and nums[stack[-1]] < nums[i]:
        idx = stack.pop()
        result[idx] = i - idx
    stack.append(i)
```

---

## 🔍 Binary Search

### Core Concept
Halve the search space each time — works on **sorted** data. O(log n) time.

### Standard Template
```python
left, right = 0, len(nums) - 1
while left <= right:
    mid = left + (right - left) // 2   # avoids overflow
    if nums[mid] == target:
        return mid
    elif nums[mid] < target:
        left = mid + 1
    else:
        right = mid - 1
return -1
```

### Pattern: Search on Answer Space
```python
# When searching for minimum/maximum satisfying a condition
left, right = min_possible, max_possible
while left < right:
    mid = (left + right) // 2
    if condition(mid):
        right = mid      # shrink right
    else:
        left = mid + 1   # shrink left
return left
```

---

## 🌳 Trees

### Core Concept
Hierarchical structure. Binary Tree: each node has at most 2 children.

### Node Definition
```python
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
```

### Traversals
```python
# DFS - Inorder (Left → Root → Right) → sorted order for BST
def inorder(root):
    if not root: return []
    return inorder(root.left) + [root.val] + inorder(root.right)

# DFS - Preorder (Root → Left → Right) → tree copy
def preorder(root):
    if not root: return []
    return [root.val] + preorder(root.left) + preorder(root.right)

# DFS - Postorder (Left → Right → Root) → delete tree
def postorder(root):
    if not root: return []
    return postorder(root.left) + postorder(root.right) + [root.val]

# BFS - Level Order
from collections import deque
def level_order(root):
    if not root: return []
    q, result = deque([root]), []
    while q:
        level = []
        for _ in range(len(q)):
            node = q.popleft()
            level.append(node.val)
            if node.left: q.append(node.left)
            if node.right: q.append(node.right)
        result.append(level)
    return result
```

---

## ⛰️ Heap / Priority Queue

### Core Concept
Efficient **min/max** element access. Python's `heapq` is a **min-heap**.

```python
import heapq

# Min-heap
heap = []
heapq.heappush(heap, val)
min_val = heapq.heappop(heap)   # O(log n)
min_val = heap[0]                # peek O(1)

# Max-heap (negate values)
heapq.heappush(heap, -val)
max_val = -heapq.heappop(heap)

# Heapify existing list (in-place): O(n)
heapq.heapify(lst)
```

---

## 🕸️ Graphs

### Core Concept
Collection of nodes (vertices) connected by edges. Can be directed/undirected, weighted/unweighted.

### Representations
```python
# Adjacency List (most common)
graph = {0: [1, 2], 1: [0, 3], 2: [0], 3: [1]}

# Build from edge list
from collections import defaultdict
graph = defaultdict(list)
for u, v in edges:
    graph[u].append(v)
    graph[v].append(u)  # undirected
```

### DFS (Recursive)
```python
def dfs(node, visited, graph):
    visited.add(node)
    for neighbor in graph[node]:
        if neighbor not in visited:
            dfs(neighbor, visited, graph)
```

### BFS
```python
from collections import deque
def bfs(start, graph):
    visited = {start}
    queue = deque([start])
    while queue:
        node = queue.popleft()
        for neighbor in graph[node]:
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)
```

---

## 🔙 Backtracking

### Core Concept
Try all possibilities, **undo** (backtrack) when a path doesn't work. Think of it as a decision tree.

### Template
```python
def backtrack(start, current_path, result):
    # Base case: valid solution found
    if is_valid(current_path):
        result.append(current_path[:])  # copy!
        return
    
    for choice in choices:
        # Make choice
        current_path.append(choice)
        
        # Recurse
        backtrack(start + 1, current_path, result)
        
        # Undo choice (BACKTRACK)
        current_path.pop()
```

---

## ⚡ Dynamic Programming

### Core Concept
Break problem into **subproblems**, solve each once, store results (memoization/tabulation).

### Top-Down (Memoization)
```python
from functools import lru_cache

@lru_cache(maxsize=None)
def dp(i):
    # base case
    if i <= 1: return i
    # recurrence
    return dp(i-1) + dp(i-2)
```

### Bottom-Up (Tabulation)
```python
n = len(nums)
dp = [0] * (n + 1)
dp[0] = base_case_0
dp[1] = base_case_1
for i in range(2, n + 1):
    dp[i] = dp[i-1] + dp[i-2]  # recurrence relation
```

### Common DP Patterns
| Pattern | Example Problems |
|---|---|
| Linear DP | Climbing Stairs, House Robber |
| Kadane's (Max Subarray) | Maximum Subarray |
| 0/1 Knapsack | Partition Equal Subset Sum |
| Unbounded Knapsack | Coin Change |
| LCS / LIS | Longest Increasing Subsequence |
| Matrix DP | Unique Paths |
| Palindrome DP | Longest Palindromic Substring |

---

## 📈 Big-O Complexity Reference

### Time Complexity (Best to Worst)
| Notation | Name | Example |
|---|---|---|
| O(1) | Constant | Hash map lookup |
| O(log n) | Logarithmic | Binary search |
| O(n) | Linear | Single loop |
| O(n log n) | Log-linear | Merge sort |
| O(n²) | Quadratic | Nested loops |
| O(2ⁿ) | Exponential | Backtracking (unoptimized) |
| O(n!) | Factorial | All permutations |

### Space Complexity
| Structure | Space |
|---|---|
| Array of n elements | O(n) |
| Recursion depth d | O(d) |
| Hash map with n keys | O(n) |
| Constant variables | O(1) |

---

## 🏷️ Problem-Solving Framework

When you see a new problem, ask:

1. **Input type?** Array, string, linked list, tree, graph?
2. **Output type?** Value, index, list, boolean?
3. **Sorted?** → Binary search / Two pointers
4. **Pairs/triplets?** → Two pointers / Hash map
5. **Substring/subarray?** → Sliding window
6. **Tree?** → DFS or BFS?
7. **Optimal substructure?** → DP
8. **All possibilities?** → Backtracking

---

*📝 Notes are updated daily as new concepts are learned.*
*Last updated: Day 00 (Setup)*

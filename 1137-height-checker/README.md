# 1051. Height Checker

[![Difficulty: Easy](https://img.shields.io/badge/Difficulty-Easy-brightgreen)](https://leetcode.com/problems/height-checker/)

**LeetCode:** [Height Checker](https://leetcode.com/problems/height-checker/)  
**Problem Number:** 1051  
**Difficulty:** Easy  
**Topics:** Array, Sorting

---

## 1. Problem Statement

A school is taking an annual photo of its students. The students must stand in a single line in **non-decreasing order of height**.

The array `expected` represents the correct order, where `expected[i]` is the height expected at index `i`.

You are given an integer array `heights`, representing the students' current order.

Return the **number of indices** where the current height differs from the expected height:

`heights[i] != expected[i]`

## 2. Examples

### Example 1

**Input:**
```python
heights = [1, 1, 4, 2, 1, 3]
```

**Output:**
```python
3
```

**Explanation:**

```text
heights:  [1, 1, 4, 2, 1, 3]
expected: [1, 1, 1, 2, 3, 4]
                 ^     ^  ^
```

The values at indices `2`, `4`, and `5` do not match.

### Example 2

**Input:**
```python
heights = [5, 1, 2, 3, 4]
```

**Output:**
```python
5
```

**Explanation:** The expected array is `[1, 2, 3, 4, 5]`. All five indices differ.

### Example 3

**Input:**
```python
heights = [1, 2, 3, 4, 5]
```

**Output:**
```python
0
```

**Explanation:** The array is already sorted, so every index matches.

## 3. Constraints

- `1 <= heights.length <= 100`
- `1 <= heights[i] <= 100`

---

## 4. Approach: Sorting + Element-by-Element Comparison

The expected arrangement is the sorted version of the input array.

1. Create a sorted copy of `heights`. This copy represents the expected order.
2. Compare the original array with the sorted copy at every index.
3. Whenever the values differ, increase a counter.
4. Return the counter.

Use Python's `sorted()` instead of `heights.sort()` so that the original array remains unchanged for comparison.

### Why this works

Sorting gives us the required non-decreasing arrangement. Comparing the original and sorted arrays at corresponding indices identifies exactly the positions that do not match.

## 5. Algorithm

1. Set `expected = sorted(heights)`.
2. Initialize `count = 0`.
3. Traverse every index `i` in `heights`.
4. If `heights[i] != expected[i]`, increment `count`.
5. Return `count`.

## 6. Python Solution

```python
class Solution(object):
    def heightChecker(self, heights):
        expected = sorted(heights)

        count = 0

        for i in range(len(heights)):
            if heights[i] != expected[i]:
                count += 1

        return count
```

### Code Explanation

- `expected = sorted(heights)`: creates a new list in non-decreasing order.
- `count = 0`: stores the number of mismatched positions.
- `for i in range(len(heights))`: visits every index.
- `heights[i] != expected[i]`: checks whether the current position differs from the expected arrangement.
- `count += 1`: counts a mismatch.
- `return count`: returns the total number of mismatches.

## 7. Dry Run

Input:

```python
heights = [1, 1, 4, 2, 1, 3]
```

First, create the sorted copy:

```python
expected = [1, 1, 1, 2, 3, 4]
```

Compare each position:

| Index `i` | `heights[i]` | `expected[i]` | Result | Count |
|---:|---:|---:|---|---:|
| 0 | 1 | 1 | Match | 0 |
| 1 | 1 | 1 | Match | 0 |
| 2 | 4 | 1 | Mismatch | 1 |
| 3 | 2 | 2 | Match | 1 |
| 4 | 1 | 3 | Mismatch | 2 |
| 5 | 3 | 4 | Mismatch | 3 |

The algorithm returns `3`.

## 8. Why This Solution Is Correct

Sorting the input produces the required non-decreasing order, which is the expected arrangement. The algorithm then checks every index and increments the counter exactly when the current value differs from the expected value.

Since every index is checked once, every mismatch is counted and no matching position is counted. Therefore, the returned value is exactly the number of indices where `heights[i] != expected[i]`.

## 9. Complexity Analysis

Let `n` be the length of `heights`.

| Complexity | Result | Explanation |
|---|---|---|
| Time | `O(n log n)` | Sorting takes `O(n log n)` and the comparison pass takes `O(n)`. |
| Auxiliary Space | `O(n)` | `sorted(heights)` creates a separate list of `n` elements. |

The sorting step dominates the total time complexity.

## 10. Pattern Recognition

**Pattern: Sorting + Array Comparison**

Use this pattern when:
- You need to compare an array with its sorted arrangement.
- You need to count positions that differ after sorting.
- You want to preserve the original array while creating the expected order.

### Related Problems

- [912. Sort an Array](https://leetcode.com/problems/sort-an-array/)
- [1122. Relative Sort Array](https://leetcode.com/problems/relative-sort-array/)

## 11. Key Takeaway

The expected order is simply the sorted input. Once we create that sorted copy, one traversal is enough to count all mismatched indices.

**Sort → Compare → Count.**

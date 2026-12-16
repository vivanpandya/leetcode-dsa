# 378. Kth Smallest Element in a Sorted Matrix

[![LeetCode](https://img.shields.io/badge/LeetCode-378-orange?logo=leetcode)](https://leetcode.com/problems/kth-smallest-element-in-a-sorted-matrix/)
![Difficulty](https://img.shields.io/badge/Difficulty-Medium-orange)
![Topic](https://img.shields.io/badge/Topic-Binary%20Search-blue)
![Language](https://img.shields.io/badge/Language-Python-3776AB?logo=python&logoColor=white)

> Find the kth smallest element in a matrix whose rows and columns are sorted in non-decreasing order, using less than O(n²) extra memory.

## Table of Contents
- [Problem Statement](#problem-statement)
- [Examples](#examples)
- [Constraints](#constraints)
- [Key Observations](#key-observations)
- [Approach](#approach-binary-search-on-the-answer)
- [Python Solution](#python-solution)
- [Counting Function](#how-the-counting-function-works)
- [Dry Run](#dry-run)
- [Correctness](#correctness-explanation)
- [Complexity](#complexity-analysis)
- [Common Mistakes](#common-mistakes)
- [Alternative: Min Heap](#alternative-approach-min-heap)
- [Related Problems](#related-problems)

---

## Problem Statement

You are given an `n x n` matrix in which every row and every column is sorted in ascending (non-decreasing) order.

Return the **kth smallest element** in the matrix.

The kth smallest element is determined by sorted order, not by distinct values. Duplicate values are counted separately.

The solution must use less than `O(n²)` extra memory.

## Examples

### Example 1

**Input:**
```python
matrix = [
    [1, 5, 9],
    [10, 11, 13],
    [12, 13, 15]
]
k = 8
```

**Output:**
```python
13
```

**Explanation:** The sorted elements are `[1, 5, 9, 10, 11, 12, 13, 13, 15]`. The 8th smallest element is `13`.

### Example 2

**Input:**
```python
matrix = [[-5]]
k = 1
```

**Output:**
```python
-5
```

## Constraints

- `n == matrix.length == matrix[i].length`
- `1 <= n <= 300`
- `-10⁹ <= matrix[i][j] <= 10⁹`
- Every row and every column is sorted in non-decreasing order.
- `1 <= k <= n²`

---

## Key Observations

Because rows and columns are sorted:

- The smallest element is `matrix[0][0]`.
- The largest element is `matrix[n - 1][n - 1]`.

Therefore, the answer lies in this value range:

```text
matrix[0][0] <= answer <= matrix[n - 1][n - 1]
```

Instead of sorting or flattening the matrix, binary search over possible **values**. For each candidate `mid`, count how many matrix elements are less than or equal to `mid`.

The count is monotonic: when `mid` increases, the number of elements `<= mid` never decreases.

- If `count < k`, the kth smallest element must be greater than `mid`.
- If `count >= k`, the kth smallest element is at most `mid`.

This monotonic condition allows binary search.

---

## Approach: Binary Search on the Answer

### Step 1: Set the search boundaries

```python
left = matrix[0][0]
right = matrix[n - 1][n - 1]
```

We are searching over values, not indices.

### Step 2: Calculate the middle value

```python
mid = (left + right) // 2
```

### Step 3: Count elements less than or equal to `mid`

Use the sorted rows and columns to count in `O(n)` time.

Start at the **bottom-left corner**:

- If `matrix[row][col] <= mid`, every element above it in that column is also `<= mid`. Add `row + 1` to the count and move right.
- If `matrix[row][col] > mid`, every element below it in that row is also too large. Move up.

Continue until the pointer leaves the matrix.

### Step 4: Adjust the binary search range

- If `count < k`, set `left = mid + 1`.
- Otherwise, set `right = mid`. The current value may be the answer, so keep it in the range.

### Step 5: Return the answer

When `left == right`, that value is the smallest value for which at least `k` matrix elements are less than or equal to it. Return `left`.

---

## Python Solution

**Optimized solution — Binary Search + Bottom-Left Counting**

```python
class Solution:
    def kthSmallest(self, matrix, k):
        n = len(matrix)

        left = matrix[0][0]
        right = matrix[n - 1][n - 1]

        while left < right:
            mid = (left + right) // 2

            count = 0
            row = n - 1
            col = 0

            while row >= 0 and col < n:
                if matrix[row][col] <= mid:
                    count += row + 1
                    col += 1
                else:
                    row -= 1

            if count < k:
                left = mid + 1
            else:
                right = mid

        return left
```

### Code walkthrough

| Code | Purpose |
|---|---|
| `n = len(matrix)` | Gets the matrix dimension. |
| `left = matrix[0][0]` | Sets the smallest possible answer. |
| `right = matrix[n - 1][n - 1]` | Sets the largest possible answer. |
| `mid = (left + right) // 2` | Tests a candidate value. |
| `row = n - 1`, `col = 0` | Starts counting from the bottom-left corner. |
| `count += row + 1` | Counts the current element and all elements above it in that column. |
| `col += 1` | Moves right when the current value is small enough. |
| `row -= 1` | Moves up when the current value is too large. |
| `left = mid + 1` | Searches larger values if fewer than `k` elements qualify. |
| `right = mid` | Searches smaller values if at least `k` elements qualify. |
| `return left` | Returns the smallest value satisfying the condition. |

---

## How the Counting Function Works

Consider this matrix and candidate `mid = 12`:

```text
[
    [ 1,  5,  9],
    [10, 11, 13],
    [12, 13, 15]
]
```

Start at the bottom-left element, `12`.

1. `12 <= 12`: count the three elements in that column (`1`, `10`, `12`). Add `row + 1 = 3`. Move right.
2. `13 > 12`: move up.
3. `11 <= 12`: count the two elements above and including it in that column (`5`, `11`). Add `2`. Move right.
4. `13 > 12`: move up.
5. `9 <= 12`: count the one element above and including it in that column (`9`). Add `1`. Move right and finish.

Total:

```text
count = 3 + 2 + 1 = 6
```

There are 6 elements less than or equal to 12. Since `k = 8`, the kth smallest element must be greater than 12.

---

## Dry Run

**Input:**
```python
matrix = [
    [1, 5, 9],
    [10, 11, 13],
    [12, 13, 15]
]
k = 8
```

Initial boundaries:

```text
left  = 1
right = 15
```

### Binary Search Iterations

| Iteration | `left` | `right` | `mid` | Count of elements `<= mid` | Decision |
|---|---:|---:|---:|---:|---|
| 1 | 1 | 15 | 8 | 2 | `2 < 8`, search right |
| 2 | 9 | 15 | 12 | 6 | `6 < 8`, search right |
| 3 | 13 | 15 | 14 | 8 | `8 >= 8`, search left |
| 4 | 13 | 14 | 13 | 8 | `8 >= 8`, search left |

After the fourth iteration:

```text
left = 13
right = 13
```

The loop stops because `left == right`.

**Output:**
```python
13
```

### Why use `right = mid` instead of `right = mid - 1`?

When `count >= k`, `mid` itself might be the kth smallest value. We keep it in the search range while checking whether a smaller valid value exists.

---

## Correctness Explanation

**1. The answer is inside the initial range.**  
Because every row and column is sorted, the smallest value is `matrix[0][0]` and the largest is `matrix[n - 1][n - 1]`. The kth smallest value must lie between them.

**2. The counting procedure is correct.**  
Starting at the bottom-left:
- If the current value is `<= mid`, all elements above it in that column are also `<= mid`, so adding `row + 1` is correct.
- If the current value is `> mid`, all elements below it in that row are also `> mid`, so moving upward safely excludes them.

Thus, the procedure counts exactly the number of elements `<= mid`.

**3. Binary search preserves the answer.**
- If fewer than `k` elements are `<= mid`, the kth smallest value must be greater than `mid`.
- If at least `k` elements are `<= mid`, the kth smallest value is at most `mid`.

The search always retains the kth smallest value. When the boundaries meet, the remaining value is the smallest value with at least `k` elements less than or equal to it. That is exactly the kth smallest element.

---

## Complexity Analysis

Let:

- `n` = number of rows and columns.
- `V = matrix[n - 1][n - 1] - matrix[0][0] + 1`, the size of the inclusive value range.

| Complexity | Cost | Explanation |
|---|---|---|
| Time | `O(n log V)` | Binary search performs `O(log V)` iterations; each counting traversal takes `O(n)` time. |
| Auxiliary Space | `O(1)` | Only a fixed number of variables are used. |

The counting traversal is `O(n)` because each step moves either one row upward or one column rightward, and neither pointer moves more than `n` times.

The value range can be as large as approximately `2 × 10⁹`, so binary search requires at most about 31 iterations. The algorithm does not allocate another matrix or list.

**Follow-up:** This solution achieves constant extra memory, `O(1)`.

---

## Common Mistakes

1. **Flattening and sorting the matrix:** Creating a separate list requires `O(n²)` extra space and sorting takes `O(n² log n)` time.
2. **Counting only distinct values:** Duplicates must be counted separately.
3. **Starting from an arbitrary corner:** The bottom-left or top-right corner supports the efficient counting traversal. The top-left corner does not provide the same elimination property.
4. **Moving in the wrong direction:** From the bottom-left, move right when the current value is small enough, and move up when it is too large.
5. **Using `right = mid - 1`:** When `count >= k`, `mid` may itself be the answer. Use `right = mid`.
6. **Using incorrect boundaries:** The minimum and maximum values are at `matrix[0][0]` and `matrix[n - 1][n - 1]`.

---

## Alternative Approach: Min Heap

A min heap is another valid approach:

1. Insert the first element of each row into a min heap, along with its row and column indices.
2. Remove the smallest element `k` times.
3. After removing an element, insert the next element from that same row if one exists.
4. The kth removed value is the answer.

Typical complexity:

- **Time:** `O(k log n)`
- **Space:** `O(n)`

This can be useful when `k` is relatively small. The binary-search solution above is preferable when constant extra memory is required.

---

## Related Problems

| # | Problem | Main Pattern |
|---:|---|---|
| 704 | [Binary Search](https://leetcode.com/problems/binary-search/) | Basic Binary Search |
| 33 | [Search in Rotated Sorted Array](https://leetcode.com/problems/search-in-rotated-sorted-array/) | Modified Binary Search |
| 34 | [Find First and Last Position of Element in Sorted Array](https://leetcode.com/problems/find-first-and-last-position-of-element-in-sorted-array/) | Boundary Binary Search |
| 35 | [Search Insert Position](https://leetcode.com/problems/search-insert-position/) | Binary Search |
| 875 | [Koko Eating Bananas](https://leetcode.com/problems/koko-eating-bananas/) | Binary Search on Answer |
| 1011 | [Capacity To Ship Packages Within D Days](https://leetcode.com/problems/capacity-to-ship-packages-within-d-days/) | Binary Search on Answer |
| 1482 | [Minimum Number of Days to Make m Bouquets](https://leetcode.com/problems/minimum-number-of-days-to-make-m-bouquets/) | Binary Search on Answer |
| 378 | [Kth Smallest Element in a Sorted Matrix](https://leetcode.com/problems/kth-smallest-element-in-a-sorted-matrix/) | Binary Search + Matrix Traversal |

---

## Key Takeaways

- Use the sorted rows and columns instead of sorting all matrix elements.
- Binary search over the **value range**, not matrix indices.
- Count values `<= mid` using bottom-left traversal in `O(n)` time.
- Keep duplicates in the count.
- The solution runs in `O(n log V)` time and uses `O(1)` auxiliary space.

**Pattern to remember:** When a problem asks for the kth smallest/largest value and you can efficiently count how many elements satisfy a candidate value, consider **Binary Search on the Answer**.

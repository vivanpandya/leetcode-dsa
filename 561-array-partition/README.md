# 561. Array Partition

[![LeetCode](https://img.shields.io/badge/LeetCode-561-orange?logo=leetcode)](https://leetcode.com/problems/array-partition/)
![Difficulty](https://img.shields.io/badge/Difficulty-Easy-brightgreen)
![Topics](https://img.shields.io/badge/Topics-Greedy%20%7C%20Sorting-blue)
![Language](https://img.shields.io/badge/Language-Python-3776AB?logo=python&logoColor=white)

## Problem Statement

Given an integer array `nums` containing `2n` integers, divide the elements into `n` pairs:

`(a1, b1), (a2, b2), ..., (an, bn)`

For every pair, take its smaller value, `min(ai, bi)`. Return the maximum possible sum of these minimum values:

`min(a1, b1) + min(a2, b2) + ... + min(an, bn)`.

## Examples

### Example 1

**Input**
```python
nums = [1, 4, 3, 2]
```

**Output**
```python
4
```

**Explanation**

The possible pairings (ignoring order within each pair) are:

| Pairing | Sum of minimums |
|---|---:|
| `(1, 4), (2, 3)` | `1 + 2 = 3` |
| `(1, 3), (2, 4)` | `1 + 2 = 3` |
| `(1, 2), (3, 4)` | `1 + 3 = 4` |

The maximum possible sum is `4`.

### Example 2

**Input**
```python
nums = [6, 2, 6, 5, 1, 2]
```

**Output**
```python
9
```

**Explanation**

One optimal pairing is `(2, 1), (2, 5), (6, 6)`.

`min(2, 1) + min(2, 5) + min(6, 6) = 1 + 2 + 6 = 9`.

## Constraints

- `1 <= n <= 10^4`
- `nums.length == 2 * n`
- `-10^4 <= nums[i] <= 10^4`

---

## Approach: Greedy + Sorting

### Key Observation

To maximize the sum of pair minimums, sort the array in ascending order and pair adjacent elements.

After sorting:

```text
[smallest, second_smallest, ..., largest]
```

Create pairs:

```text
(nums[0], nums[1])
(nums[2], nums[3])
(nums[4], nums[5])
...
```

The first element of each pair is its minimum. Therefore, we only need to add the elements at indices `0, 2, 4, ...`.

### Why does this work?

Each pair contributes only its smaller element. Pairing a small number with a much larger number does not increase that pair's contribution, and can leave less useful partners for the remaining numbers.

For four sorted values `a <= b <= c <= d`, adjacent pairing contributes:

`min(a, b) + min(c, d) = a + c`.

This is at least as large as the contribution from either alternative pairing. Applying this exchange argument across the sorted array shows that pairing adjacent values is optimal.

## Algorithm

1. Sort `nums` in ascending order.
2. Initialize `total = 0`.
3. Iterate from index `0` to the end, increasing the index by `2`.
4. Add `nums[i]` to `total`.
5. Return `total`.

## Python Solution

```python
class Solution:
    def arrayPairSum(self, nums):
        nums.sort()

        total = 0

        for i in range(0, len(nums), 2):
            total += nums[i]

        return total
```

### Code Explanation

- `nums.sort()` sorts the array in ascending order.
- `range(0, len(nums), 2)` visits the first element of every adjacent pair.
- `total += nums[i]` adds that pair's minimum to the answer.
- `return total` returns the maximum possible sum.

---

## Dry Run

**Input**

```python
nums = [6, 2, 6, 5, 1, 2]
```

### Step 1: Sort the array

```text
Before: [6, 2, 6, 5, 1, 2]
After:  [1, 2, 2, 5, 6, 6]
```

### Step 2: Form adjacent pairs

```text
Pair 1: (1, 2) -> minimum = 1
Pair 2: (2, 5) -> minimum = 2
Pair 3: (6, 6) -> minimum = 6
```

### Step 3: Trace the loop

| Iteration | Index `i` | `nums[i]` | Pair | `total` |
|---:|---:|---:|---|---:|
| 1 | 0 | 1 | `(1, 2)` | 1 |
| 2 | 2 | 2 | `(2, 5)` | 3 |
| 3 | 4 | 6 | `(6, 6)` | 9 |

### Step 4: Return

```python
return 9
```

**Final output:** `9`

## Why This Solution Works

After sorting, each adjacent pair has its smaller value at the even index. Pairing neighbors ensures that larger values are not unnecessarily used as partners for the smallest values, allowing the sum of pair minimums to be maximized.

Therefore, adding `nums[0]`, `nums[2]`, `nums[4]`, and so on produces the optimal answer.

## Complexity Analysis

Let `N` be the total number of elements in `nums` (`N = 2n`).

| Complexity | Cost | Explanation |
|---|---:|---|
| Time | `O(N log N)` | Sorting takes `O(N log N)`; the loop takes `O(N)`. |
| Auxiliary space | Depends on Python's sorting implementation | The loop itself uses `O(1)` extra space; Python's in-place sort may use temporary memory. |

Overall time complexity:

`O(N log N)`

## Pattern Recognition

**Pattern: Greedy + Sorting**

Recognize this pattern when:
- You must form pairs from an array.
- Each pair contributes its minimum value.
- You need to maximize the sum of those contributions.
- Sorting can arrange elements so that local pairing choices produce a global optimum.

**Core takeaway:** Sort the array, pair adjacent elements, and add the values at even indices.

## Related Problems

- [628. Maximum Product of Three Numbers](https://leetcode.com/problems/maximum-product-of-three-numbers/)
- [455. Assign Cookies](https://leetcode.com/problems/assign-cookies/)
- [881. Boats to Save People](https://leetcode.com/problems/boats-to-save-people/)

---

*Solution language: Python 3 · Technique: Greedy + Sorting*

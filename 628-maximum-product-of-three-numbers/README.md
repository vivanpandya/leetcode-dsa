# 628. Maximum Product of Three Numbers

[![LeetCode](https://img.shields.io/badge/LeetCode-628-orange?logo=leetcode)](https://leetcode.com/problems/maximum-product-of-three-numbers/)
![Difficulty](https://img.shields.io/badge/Difficulty-Easy-brightgreen)
![Topics](https://img.shields.io/badge/Topics-Sorting%20%7C%20Greedy-blue)
![Language](https://img.shields.io/badge/Language-Python-3776AB?logo=python&logoColor=white)

## Problem Statement

You are given an integer array `nums`.

Choose three numbers from the array such that their product is as large as possible. Return that maximum product.

The array may contain negative numbers, so the three largest values do not always produce the maximum product.

## Examples

### Example 1

**Input**
```python
nums = [1, 2, -3]
```

**Output**
```python
-6
```

**Explanation**

There are exactly three numbers, so the only possible product is:

`1 * 2 * -3 = -6`

### Example 2

**Input**
```python
nums = [1, 2, 3, 4]
```

**Output**
```python
24
```

**Explanation**

The three largest values produce the maximum product:

`2 * 3 * 4 = 24`

### Example 3

**Input**
```python
nums = [-1, -2, -3]
```

**Output**
```python
-6
```

**Explanation**

There are exactly three numbers, so the only possible product is:

`(-1) * (-2) * (-3) = -6`

## Constraints

- `3 <= nums.length <= 10^4`
- `-1000 <= nums[i] <= 1000`

---

## Approach: Sorting + Greedy

### Key Observation

There are two important possibilities for the maximum product:

1. **The three largest numbers.** If they are positive (or otherwise give the best product), their product may be the answer.
2. **The two smallest numbers and the largest number.** The two smallest values may both be negative. Multiplying two negative numbers gives a positive result, which can create a larger product when multiplied by the largest value.

For example:

```text
nums = [-10, -10, 1, 2, 3]
```

The three largest values give:

`1 * 2 * 3 = 6`

But the two smallest values and the largest give:

`(-10) * (-10) * 3 = 300`

So we must compare both candidates.

## Algorithm

1. Sort `nums` in ascending order.
2. Calculate the product of the three largest values: `nums[-1] * nums[-2] * nums[-3]`.
3. Calculate the product of the two smallest values and the largest value: `nums[0] * nums[1] * nums[-1]`.
4. Return the larger of these two products.

## Python Solution

```python
class Solution:
    def maximumProduct(self, nums):
        nums.sort()

        case1 = nums[-1] * nums[-2] * nums[-3]
        case2 = nums[0] * nums[1] * nums[-1]

        return max(case1, case2)
```

### Code Explanation

- `nums.sort()` arranges the numbers in ascending order.
- `nums[-1]`, `nums[-2]`, and `nums[-3]` are the three largest values.
- `nums[0]` and `nums[1]` are the two smallest values.
- `case1` and `case2` store the only two candidate products that can be optimal.
- `max(case1, case2)` returns the maximum product.

---

## Dry Run

**Input**

```python
nums = [-10, -10, 1, 2, 3]
```

### Step 1: Sort the array

```text
Before: [-10, -10, 1, 2, 3]
After:  [-10, -10, 1, 2, 3]
```

### Step 2: Calculate Case 1 — three largest values

```text
3 largest values: 1, 2, 3

case1 = 1 * 2 * 3
      = 6
```

### Step 3: Calculate Case 2 — two smallest and the largest

```text
2 smallest values: -10, -10
Largest value:      3

case2 = (-10) * (-10) * 3
      = 100 * 3
      = 300
```

### Step 4: Compare both products

```python
max(6, 300)  # 300
```

**Final output:** `300`

## Why This Solution Works

After sorting, any optimal selection of three values must be one of these two forms:

- The three largest values.
- The two smallest values together with the largest value.

If a selected triple contains only one negative value, choosing the three largest values is at least as good. If it contains two negative values, the best possible negative pair comes from the two smallest values, and the best third value is the largest. A triple of three negative values cannot beat the two candidate products when at least one non-negative value is available; when all values are negative, the three largest values give the least negative product.

Comparing the two candidates therefore covers the possible maximum products.

## Complexity Analysis

Let `N` be the number of elements in `nums`.

| Complexity | Cost | Explanation |
|---|---:|---|
| Time | `O(N log N)` | Sorting takes `O(N log N)`; calculating and comparing the two products takes `O(1)`. |
| Auxiliary space | Depends on Python's sorting implementation | The product calculations use `O(1)` extra space; Python's in-place sort may use temporary memory. |

Overall time complexity:

`O(N log N)`

## Pattern Recognition

**Pattern: Sorting + Greedy + Mathematics**

Recognize this pattern when:
- You need to maximize a product.
- Negative numbers are allowed.
- Multiplying two negative values can produce a positive result.
- The smallest and largest values both affect the answer.

**Core takeaway:** For maximum product with three selected numbers, compare the product of the three largest values with the product of the two smallest values and the largest value.

## Related Problems

- [1913. Maximum Product Difference Between Two Pairs](https://leetcode.com/problems/maximum-product-difference-between-two-pairs/)
- [1464. Maximum Product of Two Elements in an Array](https://leetcode.com/problems/maximum-product-of-two-elements-in-an-array/)
- [1528. Shuffle String](https://leetcode.com/problems/shuffle-string/)

---

*Solution language: Python 3 · Technique: Sorting + Greedy*

# 324. Wiggle Sort II

[LeetCode Problem](https://leetcode.com/problems/wiggle-sort-ii/)  
**Difficulty:** Medium  
**Topics:** Array, Sorting, Two Pointers

---

## Problem Statement

Given an integer array `nums`, reorder it so that:

```text
nums[0] < nums[1] > nums[2] < nums[3] ...
```

The input is guaranteed to have a valid answer.

## Examples

**Example 1**

```text
Input:  nums = [1,5,1,1,6,4]
Output: [1,6,1,5,1,4]
```

Another valid output is `[1,4,1,5,1,6]`.

**Example 2**

```text
Input:  nums = [1,3,2,2,3,1]
Output: [2,3,1,3,1,2]
```

## Constraints

- `1 <= nums.length <= 5 * 10^4`
- `0 <= nums[i] <= 5000`
- A valid answer is guaranteed to exist.

---

## Approach: Sort and Interleave Two Halves

The required pattern alternates between smaller and larger values:

- Even indices (`0, 2, 4, ...`) receive smaller values.
- Odd indices (`1, 3, 5, ...`) receive larger values.

Steps:

1. Sort the array.
2. Split it into a smaller half and a larger half.
3. Reverse both halves.
4. Fill the even indices using the reversed smaller half.
5. Fill the odd indices using the reversed larger half.

Reversing the halves is important when duplicates exist. It places the largest values of each half first and helps keep equal values apart, preserving the strict inequalities.

## Algorithm

1. Create a sorted copy of `nums`.
2. Calculate `mid = (len(nums) + 1) // 2`.
3. Store the first half in reverse order in `small`.
4. Store the second half in reverse order in `large`.
5. Assign `small` to `nums[::2]`.
6. Assign `large` to `nums[1::2]`.
7. Return `nums`.

## Python Solution

```python
class Solution:
    def wiggleSort(self, nums):
        sorted_nums = sorted(nums)

        mid = (len(nums) + 1) // 2

        small = sorted_nums[:mid][::-1]
        large = sorted_nums[mid:][::-1]

        nums[::2] = small
        nums[1::2] = large

        return nums
```

## Dry Run

Input:

```text
nums = [1, 5, 1, 1, 6, 4]
```

**Step 1: Sort the array**

```text
sorted_nums = [1, 1, 1, 4, 5, 6]
```

**Step 2: Find the middle and split**

```text
mid = (6 + 1) // 2 = 3

Smaller half = [1, 1, 1]
Larger half  = [4, 5, 6]
```

**Step 3: Reverse both halves**

```text
small = [1, 1, 1]
large = [6, 5, 4]
```

**Step 4: Interleave the halves**

Even indices receive `small`; odd indices receive `large`.

```text
Index:  0  1  2  3  4  5
Value: [1, 6, 1, 5, 1, 4]
```

Final result:

```text
[1, 6, 1, 5, 1, 4]
```

Check the required pattern:

```text
1 < 6 > 1 < 5 > 1 < 4
```

Every inequality is satisfied.

---

## Why This Works

After sorting, every element in the smaller half is less than or equal to every element in the larger half.

Placing the smaller-half values at even indices and larger-half values at odd indices creates the low-high arrangement. Reversing both halves controls the order in which duplicates are placed. This separation is what helps maintain the strict `<` and `>` conditions, even when the input contains repeated values.

The problem guarantees that a valid arrangement exists, so this construction is sufficient for the given input.

## Complexity Analysis

Let `n` be the number of elements.

| Complexity | Cost | Explanation |
|---|---:|---|
| Time | `O(n log n)` | Sorting takes `O(n log n)`; splitting and interleaving take `O(n)`. |
| Space | `O(n)` | The sorted copy and the two halves require linear additional space. |

**Follow-up:** An `O(n)` time and/or `O(1)` extra-space solution is possible with a more advanced technique based on median selection, virtual indexing, and three-way partitioning. The solution above prioritizes a simple and reliable implementation.

## Pattern

**Sorting + Two Halves + Interleaving**

Useful when arranging values into an alternating small-large pattern.

## Key Takeaways

- The target pattern is `nums[0] < nums[1] > nums[2] < nums[3] ...`.
- Sorting separates smaller and larger values.
- Reversing both halves helps handle duplicates.
- This implementation takes `O(n log n)` time and `O(n)` extra space.

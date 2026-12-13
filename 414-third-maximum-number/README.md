# 414. Third Maximum Number

[![Difficulty: Easy](https://img.shields.io/badge/Difficulty-Easy-brightgreen)](https://leetcode.com/problems/third-maximum-number/)

**LeetCode:** [Third Maximum Number](https://leetcode.com/problems/third-maximum-number/)  
**Problem Number:** 414  
**Difficulty:** Easy  
**Topics:** Array

---

## 1. Problem Statement

You are given an integer array `nums`.

Return the **third distinct maximum** number in the array. If the third distinct maximum does not exist, return the overall maximum number.

A maximum is distinct when duplicate occurrences count as one value. For example, the distinct values in `[2, 2, 3, 1]`, in descending order, are `3`, `2`, and `1`.

## 2. Examples

### Example 1

**Input:**
```python
nums = [3, 2, 1]
```
**Output:**
```python
1
```
**Explanation:** The first, second, and third distinct maximums are `3`, `2`, and `1`.

### Example 2

**Input:**
```python
nums = [1, 2]
```
**Output:**
```python
2
```
**Explanation:** Only two distinct values exist, so return the overall maximum, `2`.

### Example 3

**Input:**
```python
nums = [2, 2, 3, 1]
```
**Output:**
```python
1
```
**Explanation:** The two occurrences of `2` count as one distinct value. The three distinct maximums are `3`, `2`, and `1`.

## 3. Constraints

- `1 <= nums.length <= 10^4`
- `-2^31 <= nums[i] <= 2^31 - 1`

**Follow-up:** Can you solve the problem in `O(n)` time?

---

## 4. Approach: One Pass Using Three Variables

We can solve this problem in one traversal without sorting the array or using an additional set.

Maintain three variables:

- `first`: largest distinct value found so far.
- `second`: second-largest distinct value found so far.
- `third`: third-largest distinct value found so far.

Initialize all three to `None` to indicate that no value has been stored yet.

For every number:
1. Skip it if it is already equal to one of the stored values. This prevents duplicates from being counted more than once.
2. If it is greater than `first`, shift the old `first` to `second` and the old `second` to `third`.
3. Otherwise, if it is greater than `second`, shift the old `second` to `third`.
4. Otherwise, if it is greater than `third`, update `third`.

At the end, return `third` if it exists. Otherwise, return `first`.

### Why use `None`?

The input can contain negative integers, including `-2^31`. Using `None` to represent an unfilled position avoids choosing a numeric sentinel that might conflict with a valid input.

## 5. Algorithm

1. Initialize `first`, `second`, and `third` to `None`.
2. Traverse each number in `nums`.
3. If the number equals one of the three stored values, skip it.
4. If `first` is empty or the number is greater than `first`, shift the stored values down and update `first`.
5. Else if `second` is empty or the number is greater than `second`, shift `second` to `third` and update `second`.
6. Else if `third` is empty or the number is greater than `third`, update `third`.
7. Return `third` if it exists; otherwise return `first`.

## 6. Python Solution

```python
class Solution(object):
    def thirdMax(self, nums):
        first = None
        second = None
        third = None

        for num in nums:

            if num == first or num == second or num == third:
                continue

            if first is None or num > first:
                third = second
                second = first
                first = num

            elif second is None or num > second:
                third = second
                second = num

            elif third is None or num > third:
                third = num

        if third is not None:
            return third

        return first
```

### Code Explanation

- `first`, `second`, `third`: store the three largest distinct values in descending order.
- The duplicate check skips values already represented among those three maximums.
- When a new largest value appears, the previous first and second values shift down one position.
- When a value belongs between the first and second maximums, it becomes the new second maximum and the previous second moves to third.
- Otherwise, a value greater than the current third maximum can replace it.
- The final condition returns the third maximum when available, or the overall maximum when fewer than three distinct values exist.

## 7. Dry Run

Input:

```python
nums = [2, 2, 3, 1]
```

Initially:

```text
first  = None
second = None
third  = None
```

### Iteration 1: `num = 2`

`first` is empty, so store `2` as the largest value.

```text
first  = 2
second = None
third  = None
```

### Iteration 2: `num = 2`

The number is already equal to `first`, so skip this duplicate.

```text
first  = 2
second = None
third  = None
```

### Iteration 3: `num = 3`

`3` is greater than `first`. Shift the existing values down and store `3` as the new largest value.

```text
first  = 3
second = 2
third  = None
```

### Iteration 4: `num = 1`

`1` is smaller than `first` and `second`, and `third` is empty. Store `1` as the third maximum.

```text
first  = 3
second = 2
third  = 1
```

Since `third` exists, the algorithm returns `1`.

### Dry Run Summary

| Iteration | Current number | `first` | `second` | `third` | Action |
|---:|---:|---:|---:|---:|---|
| 1 | 2 | 2 | `None` | `None` | Set first maximum |
| 2 | 2 | 2 | `None` | `None` | Skip duplicate |
| 3 | 3 | 3 | 2 | `None` | Shift values down |
| 4 | 1 | 3 | 2 | 1 | Set third maximum |

**Output:** `1`

## 8. Why This Solution Is Correct

The three variables maintain the three largest distinct values seen so far, in descending order.

For each new number:
- A duplicate of a stored maximum is ignored.
- A number greater than the first maximum shifts the previous first and second values down.
- A number between the first and second maximums becomes the new second maximum, shifting the old second to third.
- A number between the second and third maximums updates the third maximum.

Thus, after processing every element, `first`, `second`, and `third` represent the three largest distinct values in the complete array, whenever they exist.

If `third` exists, it is the required answer. Otherwise, `first` is the overall maximum, which the problem asks us to return when fewer than three distinct values exist.

## 9. Complexity Analysis

Let `n` be the length of `nums`.

| Complexity | Result | Explanation |
|---|---|---|
| Time | `O(n)` | Each element is processed once, using a constant number of comparisons and assignments. |
| Auxiliary Space | `O(1)` | Only three variables are maintained. |

This meets the follow-up requirement of linear time.

## 10. Pattern Recognition

**Pattern: One-Pass Traversal + Maintaining Top K Distinct Values**

This pattern is useful when:
- Finding the largest, second-largest, or third-largest distinct element.
- Maintaining a fixed number of best values while scanning an array.
- Avoiding a full sort when only a few ranked values are needed.

### Related Problems

- [215. Kth Largest Element in an Array](https://leetcode.com/problems/kth-largest-element-in-an-array/)
- [628. Maximum Product of Three Numbers](https://leetcode.com/problems/maximum-product-of-three-numbers/)

---

## 11. Key Takeaway

Instead of sorting the array, maintain the three largest **distinct** values while traversing it.

Remember:
- Skip duplicates.
- Shift values when a new maximum is found.
- If a third distinct maximum does not exist, return the overall maximum.

**One traversal → Three variables → `O(n)` time and `O(1)` auxiliary space.**

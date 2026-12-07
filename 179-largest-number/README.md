# 179. Largest Number

- **LeetCode:** [Largest Number](https://leetcode.com/problems/largest-number/)
- **Difficulty:** Medium
- **Topics:** Array, String, Greedy, Sorting, Custom Comparator

---

## 1. Problem Statement

Given a list of non-negative integers `nums`, arrange them such that they form the largest possible number and return it as a string.

The result may be very large, so return a string instead of an integer.

### Example 1

**Input:**
```python
nums = [10, 2]
```

**Output:**
```text
"210"
```

### Example 2

**Input:**
```python
nums = [3, 30, 34, 5, 9]
```

**Output:**
```text
"9534330"
```

### Constraints

- `1 <= nums.length <= 100`
- `0 <= nums[i] <= 10^9`

---

## 2. Approach: Greedy + Custom Comparator

Normal numeric sorting does not always produce the largest concatenated number.

For example, consider `3` and `30`:

- Putting `3` before `30` produces `"330"`.
- Putting `30` before `3` produces `"303"`.

Since `"330"` is larger, `3` must come before `30`.

### Key idea

For every pair of numbers represented as strings `a` and `b`, compare:

- `a + b`
- `b + a`

If `a + b` is larger, place `a` before `b`. Otherwise, place `b` before `a`.

In Python, `cmp_to_key` converts a custom comparison function into a sorting key.

---

## 3. Algorithm

1. Convert every number in `nums` into a string.
2. Define a custom comparator `compare(a, b)`:
   - If `a + b` is greater than `b + a`, return `-1` so `a` comes first.
   - If `a + b` is smaller than `b + a`, return `1` so `b` comes first.
   - If both are equal, return `0`.
3. Sort the strings using `nums.sort(key=cmp_to_key(compare))`.
4. If the first sorted string is `"0"`, return `"0"`. This handles inputs containing only zeros.
5. Join all sorted strings and return the result.

---

## 4. Python Solution

```python
from functools import cmp_to_key

class Solution(object):
    def largestNumber(self, nums):
        nums = list(map(str, nums))

        def compare(a, b):
            if a + b > b + a:
                return -1
            elif a + b < b + a:
                return 1
            else:
                return 0

        nums.sort(key=cmp_to_key(compare))

        if nums[0] == "0":
            return "0"

        return "".join(nums)
```

---

## 5. Dry Run

**Input:**

```python
nums = [3, 30, 34, 5, 9]
```

### Step 1: Convert numbers to strings

```text
["3", "30", "34", "5", "9"]
```

### Step 2: Compare pairs using concatenation

| `a` | `b` | `a + b` | `b + a` | Preferred order |
|---|---|---|---|---|
| `"3"` | `"30"` | `"330"` | `"303"` | `3, 30` |
| `"3"` | `"34"` | `"334"` | `"343"` | `34, 3` |
| `"9"` | `"5"` | `"95"` | `"59"` | `9, 5` |
| `"5"` | `"34"` | `"534"` | `"345"` | `5, 34` |

The comparator applies this rule throughout sorting.

### Step 3: Sorted order

```text
["9", "5", "34", "3", "30"]
```

### Step 4: Join the strings

```python
"".join(["9", "5", "34", "3", "30"])
```

**Output:**

```text
"9534330"
```

---

## 6. Why This Works

The final result is formed by placing the numbers next to one another. Therefore, the best order for two elements is the order that gives the larger concatenation.

For any pair `a` and `b`:

- If `a + b > b + a`, placing `a` first gives a larger result.
- Otherwise, placing `b` first is at least as good.

Sorting with this comparison arranges the elements according to which concatenation is larger. The final joined string is therefore the maximum arrangement.

The special check for `nums[0] == "0"` avoids returning strings such as `"000"` when every input number is zero.

---

## 7. Complexity Analysis

Let:

- `n` be the number of elements.
- `k` be the maximum number of digits in any element.

| Operation | Complexity |
|---|---:|
| Convert numbers to strings | `O(n * k)` |
| Sort using the comparator | `O(n log n * k)` |
| Join the strings | `O(n * k)` |

**Overall Time Complexity:** `O(n log n * k)`

**Space Complexity:** `O(n * k)` for the converted strings and sorting-related storage.

---

## 8. Pattern and Key Takeaways

### Pattern: Greedy Custom Sorting

Use this technique when a problem asks you to arrange elements to maximize or minimize a concatenated result.

The important comparison is:

```python
a + b
b + a
```

Do not sort these numbers by their numeric values or by their individual string values. Compare the two possible concatenations instead.

### Important edge case

```python
nums = [0, 0, 0]
```

The answer must be:

```text
"0"
```

not `"000"`.

### Related concepts

- Custom sorting with `cmp_to_key`
- Greedy choice
- String concatenation
- Comparator-based ordering

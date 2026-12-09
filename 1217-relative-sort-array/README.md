# 1122. Relative Sort Array

- **LeetCode:** https://leetcode.com/problems/relative-sort-array/
- **Difficulty:** Easy
- **Topics:** Array, Hash Table, Sorting, Counting Sort

---

## 1. Problem Statement

You are given two arrays, `arr1` and `arr2`.

- All elements in `arr2` are distinct.
- Every element in `arr2` also appears in `arr1`.

Sort `arr1` so that the elements that appear in `arr2` follow the same relative order as they do in `arr2`.

Any elements that do not appear in `arr2` must be placed at the end of `arr1` in ascending order.

## 2. Examples

### Example 1

```python
Input: arr1 = [2,3,1,3,2,4,6,7,9,2,19]
       arr2 = [2,1,4,3,9,6]
Output: [2,2,2,1,4,3,3,9,6,7,19]
```

### Example 2

```python
Input: arr1 = [28,6,22,8,44,17]
       arr2 = [22,28,8,6]
Output: [22,28,8,6,17,44]
```

## 3. Constraints

- `1 <= arr1.length, arr2.length <= 1000`
- `0 <= arr1[i], arr2[i] <= 1000`
- All elements of `arr2` are distinct.
- Each `arr2[i]` is present in `arr1`.

---

## 4. Approach: Frequency Counting + Custom Ordering

We can count how many times each number appears in `arr1`. Then we use `arr2` to decide the order in which those numbers should be added to the answer.

### Step 1: Build a frequency dictionary

Traverse `arr1` and count each number.

```python
count = {}

for num in arr1:
    count[num] = count.get(num, 0) + 1
```

For Example 1, the frequency dictionary is:

```python
{
    2: 3,
    3: 2,
    1: 1,
    4: 1,
    6: 1,
    7: 1,
    9: 1,
    19: 1
}
```

### Step 2: Follow the order in `arr2`

Traverse `arr2`. For each number, append it to the result as many times as it occurs in `arr1`.

```python
for num in arr2:
    result.extend([num] * count[num])
    count[num] = 0
```

Setting its count to zero marks that number as already handled.

### Step 3: Sort the remaining numbers

The numbers with a positive frequency were not in `arr2`. Add all their occurrences to a separate list and sort that list in ascending order.

### Step 4: Combine and return

Append the sorted remaining numbers to the result and return it.

---

## 5. Python Solution

```python
class Solution:
    def relativeSortArray(self, arr1, arr2):
        count = {}

        for num in arr1:
            count[num] = count.get(num, 0) + 1

        result = []

        for num in arr2:
            result.extend([num] * count[num])
            count[num] = 0

        remaining = []

        for num in count:
            if count[num] > 0:
                remaining.extend([num] * count[num])

        remaining.sort()
        result.extend(remaining)

        return result
```

---

## 6. Dry Run

Input:

```python
arr1 = [2,3,1,3,2,4,6,7,9,2,19]
arr2 = [2,1,4,3,9,6]
```

### Step 1: Count frequencies

```python
count = {
    2: 3,
    3: 2,
    1: 1,
    4: 1,
    6: 1,
    7: 1,
    9: 1,
    19: 1
}
```

### Step 2: Process `arr2`

| Current number | Frequency | Values appended |
|---:|---:|---|
| 2 | 3 | `[2,2,2]` |
| 1 | 1 | `[1]` |
| 4 | 1 | `[4]` |
| 3 | 2 | `[3,3]` |
| 9 | 1 | `[9]` |
| 6 | 1 | `[6]` |

After processing `arr2`:

```python
result = [2,2,2,1,4,3,3,9,6]
```

### Step 3: Collect elements not in `arr2`

The remaining elements are `7` and `19`.

```python
remaining = [7,19]
```

They are already in ascending order.

### Step 4: Append the remaining elements

```python
result = [2,2,2,1,4,3,3,9,6,7,19]
```

**Final output:**

```python
[2,2,2,1,4,3,3,9,6,7,19]
```

---

## 7. Why This Works

The frequency dictionary preserves the exact number of occurrences of every value in `arr1`.

By processing `arr2` from left to right and appending each value according to its frequency, we guarantee that all values shared with `arr2` appear in the required relative order.

We then collect every value whose frequency remains positive. These are precisely the values that do not appear in `arr2`. Sorting them and appending them places all remaining values at the end in ascending order.

Therefore, the returned array satisfies both ordering requirements.

---

## 8. Complexity Analysis

Let:

- `n` = length of `arr1`
- `k` = number of distinct values in `arr1`
- `r` = number of elements in `arr1` that do not appear in `arr2`, counting duplicates

### Time Complexity: `O(n + r log r)`

- Build the frequency dictionary: `O(n)` average.
- Process `arr2`: proportional to the number of elements appended, at most `O(n)`.
- Collect the remaining elements: `O(n)`.
- Sort the remaining elements: `O(r log r)`.

Overall: **`O(n + r log r)`** average time.

### Space Complexity: `O(n)`

The frequency dictionary and the result/remaining lists use at most linear extra space.

---

## 9. Pattern Recognition

**Main pattern: Frequency Counting + Custom Ordering**

Recognize this pattern when:

- One array defines the required order of another array.
- Duplicate values must be preserved.
- Values not included in the custom ordering need a separate ordering rule.

Useful Python tools:

- `dict.get(key, 0)` for frequency counting.
- `[num] * frequency` to create repeated values.
- `list.extend()` to append multiple values.
- `list.sort()` to sort the remaining elements.

### Related LeetCode Problems

- [242. Valid Anagram](https://leetcode.com/problems/valid-anagram/) — Frequency counting.
- [347. Top K Frequent Elements](https://leetcode.com/problems/top-k-frequent-elements/) — Frequency map.
- [451. Sort Characters By Frequency](https://leetcode.com/problems/sort-characters-by-frequency/) — Frequency-based ordering.
- [49. Group Anagrams](https://leetcode.com/problems/group-anagrams/) — Hash map grouping.

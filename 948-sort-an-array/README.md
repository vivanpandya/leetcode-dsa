# 912. Sort an Array

[![LeetCode](https://img.shields.io/badge/LeetCode-912-orange?logo=leetcode)](https://leetcode.com/problems/sort-an-array/)
![Difficulty](https://img.shields.io/badge/Difficulty-Medium-orange)
![Language](https://img.shields.io/badge/Language-Python-3776AB?logo=python&logoColor=white)
![Algorithm](https://img.shields.io/badge/Algorithm-Heap%20Sort-blue)

## Problem

Given an integer array `nums`, sort it in ascending order and return it.

Do not use built-in sorting functions. The required time complexity is `O(n log n)`, with the smallest possible extra space.

### Examples

**Example 1**
```text
Input:  nums = [5,2,3,1]
Output: [1,2,3,5]
```

**Example 2**
```text
Input:  nums = [5,1,1,2,0,0]
Output: [0,0,1,1,2,5]
```

### Constraints

- `1 <= nums.length <= 5 * 10^4`
- `-5 * 10^4 <= nums[i] <= 5 * 10^4`

---

## Approach: Heap Sort

Use a **Max Heap**, a binary heap in which every parent is greater than or equal to its children. Therefore, the largest value is always at index `0`.

For an element at index `i` in a zero-indexed array:

- Left child: `2 * i + 1`
- Right child: `2 * i + 2`
- Parent: `(i - 1) // 2`

### Main idea

1. Build a Max Heap from the array.
2. Swap the root (largest value) with the last element in the active heap.
3. Reduce the heap size by one. The swapped element is now in its final sorted position.
4. Restore the Max Heap property in the remaining heap.
5. Repeat until the array is sorted.

The implementation below works directly on `nums` and does not use `sort()` or `sorted()`.

## Python Solution

This version uses **iterative heapify**, avoiding recursion and keeping auxiliary space at `O(1)`.

```python
class Solution:
    def sortArray(self, nums):
        n = len(nums)

        def heapify(size, root):
            while True:
                largest = root
                left = 2 * root + 1
                right = 2 * root + 2

                if left < size and nums[left] > nums[largest]:
                    largest = left

                if right < size and nums[right] > nums[largest]:
                    largest = right

                if largest == root:
                    break

                nums[root], nums[largest] = nums[largest], nums[root]
                root = largest

        # Build a Max Heap.
        for i in range(n // 2 - 1, -1, -1):
            heapify(n, i)

        # Move the maximum to the sorted portion.
        for end in range(n - 1, 0, -1):
            nums[0], nums[end] = nums[end], nums[0]
            heapify(end, 0)

        return nums
```

## Algorithm Walkthrough

Consider:

```text
nums = [5, 2, 3, 1]
```

### Step 1: Build the Max Heap

Start from the last non-leaf node, at index `n // 2 - 1`, and move backwards to index `0`.

This input already satisfies the Max Heap property:

```text
        5
       / \
      2   3
     /
    1
```

Array representation: `[5, 2, 3, 1]`

### Step 2: Extract the maximum

Swap the root (`5`) with the last element:

```text
[1, 2, 3, 5]
```

`5` is now in its final position. Restore the heap using only the first three elements:

```text
[3, 2, 1, 5]
```

### Step 3: Extract the next maximum

Swap `3` with the last element in the active heap, then heapify the remaining two elements:

```text
After swap:    [1, 2, 3, 5]
After heapify: [2, 1, 3, 5]
```

### Step 4: Extract the last heap element

Swap `2` and `1`:

```text
[1, 2, 3, 5]
```

The array is sorted.

## Dry Run Summary

| Operation | Array |
|---|---|
| Initial array | `[5, 2, 3, 1]` |
| Max Heap built | `[5, 2, 3, 1]` |
| Move `5` to the end and heapify | `[3, 2, 1, 5]` |
| Move `3` to its position and heapify | `[2, 1, 3, 5]` |
| Move `2` to its position | `[1, 2, 3, 5]` |

**Final output:** `[1, 2, 3, 5]`

## Why Does It Work?

The Max Heap property guarantees that the root is the largest value in the active heap.

- Swapping the root with the last active element places the largest remaining value in its final sorted position.
- Reducing the heap size protects the sorted portion from further changes.
- Heapifying restores the Max Heap property for the remaining elements.
- Repeating this process places every value in ascending order.

The algorithm handles duplicates and negative numbers because it compares values directly; it does not assume that values are unique or non-negative.

## Complexity Analysis

Let `n` be the number of elements.

| Operation | Complexity |
|---|---:|
| Build the Max Heap | `O(n)` |
| One extraction and heap restoration | `O(log n)` |
| All extractions | `O(n log n)` |
| **Total time** | **`O(n log n)`** |
| **Auxiliary space** | **`O(1)`** |

Bottom-up heap construction takes `O(n)` time. Each of the `n - 1` extractions restores the heap in at most `O(log n)` time.

Because this implementation uses iterative heapify and swaps values inside the original list, it requires constant auxiliary space.

## Pattern Recognition

**Pattern: Heap / In-place Sorting**

Heap Sort is useful when:

- Sorting must take `O(n log n)` time.
- Built-in sorting functions are not allowed.
- You want an in-place sorting algorithm with constant auxiliary space.
- You repeatedly need to select the largest remaining element.

### Related LeetCode Problems

- [215. Kth Largest Element in an Array](https://leetcode.com/problems/kth-largest-element-in-an-array/)
- [347. Top K Frequent Elements](https://leetcode.com/problems/top-k-frequent-elements/)
- [703. Kth Largest Element in a Stream](https://leetcode.com/problems/kth-largest-element-in-a-stream/)

---

## Key Takeaway

Heap Sort builds a Max Heap, repeatedly moves its largest element to the end, and restores the remaining heap. It solves this problem in **`O(n log n)` time and `O(1)` auxiliary space**, without using Python's built-in sorting functions.

# 215. Kth Largest Element in an Array

[![LeetCode](https://img.shields.io/badge/LeetCode-215-orange?logo=leetcode)](https://leetcode.com/problems/kth-largest-element-in-an-array/)
![Difficulty](https://img.shields.io/badge/Difficulty-Medium-orange)
![Language](https://img.shields.io/badge/Language-Python-3776AB?logo=python&logoColor=white)
![Pattern](https://img.shields.io/badge/Pattern-Quickselect-blue)

> Find the kth largest element in an unsorted array without sorting the entire array.

## Table of Contents

- [Problem Statement](#problem-statement)
- [Examples](#examples)
- [Constraints](#constraints)
- [Key Observation](#key-observation)
- [Approach: Randomized Quickselect](#approach-randomized-quickselect)
- [Algorithm](#algorithm)
- [Python Solution](#python-solution)
- [Dry Run](#dry-run)
- [Why It Works](#why-it-works)
- [Complexity Analysis](#complexity-analysis)
- [Edge Cases](#edge-cases)
- [Alternative: Min Heap](#alternative-min-heap)
- [Pattern Recognition](#pattern-recognition)
- [Related Problems](#related-problems)

---

## Problem Statement

Given an integer array `nums` and an integer `k`, return the **kth largest element** in the array.

The kth largest element is determined by sorted order. It is **not** necessarily the kth distinct element. Duplicate values are counted separately.

Can you solve the problem without sorting the entire array?

## Examples

**Example 1**

```text
Input:  nums = [3, 2, 1, 5, 6, 4], k = 2
Output: 5
```

Sorted array: `[1, 2, 3, 4, 5, 6]`. The second largest element is `5`.

**Example 2**

```text
Input:  nums = [3, 2, 3, 1, 2, 4, 5, 5, 6], k = 4
Output: 4
```

Sorted array: `[1, 2, 2, 3, 3, 4, 5, 5, 6]`. The fourth largest element is `4`. Duplicate values count as separate positions.

## Constraints

- `1 <= k <= nums.length <= 10^5`
- `-10^4 <= nums[i] <= 10^4`

---

## Key Observation

For an array of length `n`, the kth largest element is at index `n - k` when the array is sorted in ascending order.

```python
target = len(nums) - k
```

For example:

```text
nums = [3, 2, 1, 5, 6, 4]
n = 6
k = 2

target = 6 - 2 = 4
```

Index `4` in ascending sorted order contains `5`.

We do not need to sort every element. **Quickselect** uses partitioning (the central idea of Quick Sort) to narrow the search to the part that can contain the target.

---

## Approach: Randomized Quickselect

Quickselect chooses a pivot and partitions the current search range into three regions:

1. Values smaller than the pivot.
2. Values equal to the pivot.
3. Values greater than the pivot.

After partitioning:

- If `target` is before the equal region, search the left region.
- If `target` is after the equal region, search the right region.
- If `target` is inside the equal region, the pivot is the answer.

This solution uses a **random pivot** to reduce the likelihood of repeatedly creating unbalanced partitions. Three-way partitioning handles duplicates efficiently.

### Why three-way partitioning?

For example:

```text
nums = [3, 2, 3, 1, 3, 4]
pivot = 3

[2, 1] | [3, 3, 3] | [4]
 smaller    equal     greater
```

All occurrences of `3` are grouped together. If the target index falls anywhere in the equal region, the answer is `3`.

## Algorithm

1. Calculate `target = len(nums) - k`.
2. Set `left = 0` and `right = len(nums) - 1`.
3. Randomly select a pivot from the active search range.
4. Initialize three pointers:
   - `low`: boundary of values smaller than the pivot.
   - `mid`: current element being examined.
   - `high`: boundary of values greater than the pivot.
5. Partition the range:
   - If `nums[mid] < pivot`, swap it with `nums[low]`, then increment `low` and `mid`.
   - If `nums[mid] > pivot`, swap it with `nums[high]`, then decrement `high`. Do not increment `mid`, because the swapped-in value still needs to be examined.
   - Otherwise, increment `mid`.
6. If `target < low`, continue in the left region.
7. If `target > high`, continue in the right region.
8. Otherwise, return `nums[target]`.

---

## Python Solution

```python
import random

class Solution:
    def findKthLargest(self, nums, k):
        target = len(nums) - k

        left = 0
        right = len(nums) - 1

        while left <= right:
            pivot = nums[random.randint(left, right)]

            low = left
            mid = left
            high = right

            while mid <= high:
                if nums[mid] < pivot:
                    nums[low], nums[mid] = nums[mid], nums[low]
                    low += 1
                    mid += 1

                elif nums[mid] > pivot:
                    nums[mid], nums[high] = nums[high], nums[mid]
                    high -= 1

                else:
                    mid += 1

            if target < low:
                right = low - 1

            elif target > high:
                left = high + 1

            else:
                return nums[target]
```

### Code Notes

- `target` is the required index in ascending sorted order.
- `random.randint(left, right)` chooses a pivot from the active range.
- `low` is the first index of the equal-to-pivot region.
- `high` is the last index of the equal-to-pivot region.
- The array is rearranged in place and may be modified.
- The solution does not call a sorting function.

---

## Dry Run

Input:

```python
nums = [3, 2, 1, 5, 6, 4]
k = 2
```

### Step 1: Calculate the target

```text
n = 6
k = 2

target = n - k
       = 6 - 2
       = 4
```

We need the element that would occupy index `4` in ascending order.

### Step 2: First partition

Suppose the random pivot is `3`.

Before partitioning:

```text
[3, 2, 1, 5, 6, 4]
```

After three-way partitioning:

```text
[2, 1] | [3] | [5, 6, 4]
```

The equal region contains index `2`. Since `target = 4` is after that region, continue searching in the right region:

```text
left = high + 1
```

The active region contains `[5, 6, 4]`.

### Step 3: Second partition

Suppose the next pivot is `5`.

The active region is partitioned as:

```text
[4] | [5] | [6]
```

The equal region contains index `4`. Since `target = 4` lies inside it, return:

```python
nums[target]  # 5
```

**Output: `5`**

> Pivot choices are illustrative. Random pivot selection can produce a different intermediate arrangement, but the returned answer remains the same.

---

## Why It Works

Partitioning guarantees that:

- Every value in the left region is smaller than the pivot.
- Every value in the equal region equals the pivot.
- Every value in the right region is greater than the pivot.

Therefore, the equal region occupies the positions that the pivot value would occupy in a fully sorted array.

The target index must be in exactly one of the three regions. We discard regions that cannot contain the target and continue only in the relevant region. If the target lies in the equal region, the pivot is the required value.

---

## Complexity Analysis

Let `n` be the number of elements.

| Complexity | Value | Explanation |
|---|---:|---|
| Average / expected time | `O(n)` | The active search range shrinks in expectation. |
| Worst-case time | `O(n^2)` | Repeated highly unbalanced partitions are possible. |
| Auxiliary space | `O(1)` | Iterative, in-place partitioning; no input-sized auxiliary array. |

Randomized pivot selection makes consistently poor partitions unlikely, so the expected running time is `O(n)`.

---

## Edge Cases

| Input | `k` | Output | Reason |
|---|---:|---:|---|
| `[1]` | `1` | `1` | Only one element. |
| `[3, 2, 1]` | `1` | `3` | Largest element. |
| `[3, 2, 1]` | `3` | `1` | Smallest element. |
| `[2, 2, 2, 2]` | `2` | `2` | All elements are equal. |
| `[3, 2, 3, 1, 2]` | `3` | `2` | Duplicates count separately. |
| `[-1, -5, 0, 3]` | `2` | `0` | Negative values are supported. |

---

## Alternative: Min Heap

A min heap of size `k` is another common solution. It keeps the `k` largest values seen so far.

1. Push each number into the heap.
2. If the heap size becomes greater than `k`, remove its smallest element.
3. After processing all values, the heap contains the `k` largest elements.
4. The heap's root is the kth largest element.

```python
import heapq

class Solution:
    def findKthLargest(self, nums, k):
        min_heap = []

        for num in nums:
            heapq.heappush(min_heap, num)

            if len(min_heap) > k:
                heapq.heappop(min_heap)

        return min_heap[0]
```

| Approach | Time | Extra Space |
|---|---:|---:|
| Randomized Quickselect | Expected `O(n)`, worst `O(n^2)` | `O(1)` |
| Min Heap of size `k` | `O(n log k)` | `O(k)` |
| Full sorting | `O(n log n)` | Depends on sorting implementation |

**When should you use each?**

- **Quickselect:** When you need one order statistic and want expected linear time.
- **Min heap:** When maintaining the kth largest value in a stream of incoming elements.
- **Sorting:** Simple to implement, but it sorts more than this problem requires.

---

## Pattern Recognition

**Main pattern: Quickselect / Partitioning**

Look for this pattern when:

- A problem asks for the kth smallest or kth largest element.
- You need one value by sorted position, not the complete sorted array.
- The problem asks for an efficient selection algorithm.
- You can partition values around a pivot.

### Related LeetCode Problems

| Problem | Main Pattern |
|---|---|
| [215. Kth Largest Element in an Array](https://leetcode.com/problems/kth-largest-element-in-an-array/) | Quickselect |
| [703. Kth Largest Element in a Stream](https://leetcode.com/problems/kth-largest-element-in-a-stream/) | Min Heap |
| [347. Top K Frequent Elements](https://leetcode.com/problems/top-k-frequent-elements/) | Heap / Bucket Sort |
| [378. Kth Smallest Element in a Sorted Matrix](https://leetcode.com/problems/kth-smallest-element-in-a-sorted-matrix/) | Heap / Binary Search |
| [973. K Closest Points to Origin](https://leetcode.com/problems/k-closest-points-to-origin/) | Heap / Quickselect |

---

## Key Takeaway

Quickselect finds an element by its sorted position without sorting the entire array.

The key conversion is:

```python
target = len(nums) - k
```

Then partition the array and continue only in the region that can contain the target.

**Expected time: `O(n)` | Auxiliary space: `O(1)`**

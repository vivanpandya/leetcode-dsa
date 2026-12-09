# 164. Maximum Gap

- **LeetCode:** https://leetcode.com/problems/maximum-gap/
- **Difficulty:** Medium
- **Topics:** Array, Bucket Sort, Sorting

---

## 1. Problem Statement

Given an integer array `nums`, return the maximum difference between two successive elements in its sorted form.

If the array contains fewer than two elements, return `0`.

You must write an algorithm that runs in **linear time** and uses **linear extra space**.

## 2. Examples

### Example 1

```python
Input: nums = [3, 6, 9, 1]
Output: 3
```

The sorted array is `[1, 3, 6, 9]`. The consecutive differences are `2`, `3`, and `3`. The maximum gap is `3`.

### Example 2

```python
Input: nums = [10]
Output: 0
```

There is only one element, so no consecutive pair exists.

## 3. Constraints

- `1 <= nums.length <= 10^5`
- `0 <= nums[i] <= 10^9`

---

## 4. Approach: Bucket Sort

A direct solution would sort the array and calculate the differences between adjacent elements. However, comparison-based sorting takes `O(n log n)` time, while this problem requires linear time.

We can use **Bucket Sort** to meet the requirement.

### Key idea

The maximum gap does not need to occur between two values inside the same bucket. We can find it by comparing the maximum value of one non-empty bucket with the minimum value of the next non-empty bucket.

### Step 1: Handle simple cases

- If the array has fewer than two elements, return `0`.
- Find the minimum and maximum values.
- If the minimum equals the maximum, return `0`.

### Step 2: Calculate the bucket size

Let `n` be the number of elements, `minimum` the smallest value, and `maximum` the largest value.

```python
bucket_size = (maximum - minimum + n - 2) // (n - 1)
```

This is the integer form of:

\[
\left\lceil \frac{maximum-minimum}{n-1} \right\rceil
\]

The bucket size is at least `1` because `minimum != maximum`.

Calculate the number of buckets:

```python
bucket_count = (maximum - minimum) // bucket_size + 1
```

### Step 3: Store the minimum and maximum of each bucket

Create two arrays:

- `bucket_min`: smallest number in each bucket.
- `bucket_max`: largest number in each bucket.

Initialize them with positive and negative infinity so that empty buckets can be identified.

### Step 4: Place each number into a bucket

For each number:

```python
index = (num - minimum) // bucket_size
```

Update that bucket's minimum and maximum.

### Step 5: Find the maximum gap

Traverse the buckets from left to right:

- Skip empty buckets.
- Compare the current bucket's minimum with the previous non-empty bucket's maximum.
- Update the maximum gap.
- Set the current bucket's maximum as the previous maximum for the next comparison.

---

## 5. Python Solution

```python
class Solution:
    def maximumGap(self, nums):
        n = len(nums)

        if n < 2:
            return 0

        minimum = min(nums)
        maximum = max(nums)

        if minimum == maximum:
            return 0

        bucket_size = (maximum - minimum + n - 2) // (n - 1)
        bucket_count = (maximum - minimum) // bucket_size + 1

        bucket_min = [float('inf')] * bucket_count
        bucket_max = [float('-inf')] * bucket_count

        for num in nums:
            index = (num - minimum) // bucket_size

            bucket_min[index] = min(bucket_min[index], num)
            bucket_max[index] = max(bucket_max[index], num)

        max_gap = 0
        previous_max = minimum

        for i in range(bucket_count):
            if bucket_min[i] == float('inf'):
                continue

            gap = bucket_min[i] - previous_max
            max_gap = max(max_gap, gap)

            previous_max = bucket_max[i]

        return max_gap
```

---

## 6. Dry Run

Consider:

```python
nums = [3, 6, 9, 1]
```

### Step 1: Find the minimum and maximum

```python
n = 4
minimum = 1
maximum = 9
```

### Step 2: Calculate the bucket size

\[
bucketSize = \left\lceil \frac{9-1}{4-1} \right\rceil
= \left\lceil \frac{8}{3} \right\rceil
= 3
\]

Number of buckets:

\[
bucketCount = \lfloor 8/3 \rfloor + 1 = 3
\]

### Step 3: Place the numbers into buckets

The bucket index is:

```python
index = (num - minimum) // bucket_size
```

| Number | Calculation | Bucket |
|---:|---:|---:|
| 3 | `(3 - 1) // 3 = 0` | 0 |
| 6 | `(6 - 1) // 3 = 1` | 1 |
| 9 | `(9 - 1) // 3 = 2` | 2 |
| 1 | `(1 - 1) // 3 = 0` | 0 |

The buckets become:

| Bucket | Values | Minimum | Maximum |
|---|---|---:|---:|
| 0 | `[1, 3]` | 1 | 3 |
| 1 | `[6]` | 6 | 6 |
| 2 | `[9]` | 9 | 9 |

### Step 4: Calculate gaps between non-empty buckets

Initially:

```python
previous_max = 1
max_gap = 0
```

| Current bucket | Calculation | Gap | Updated `previous_max` |
|---|---:|---:|---:|
| 0 | `1 - 1` | 0 | 3 |
| 1 | `6 - 3` | 3 | 6 |
| 2 | `9 - 6` | 3 | 9 |

Therefore:

```python
return 3
```

**Output: `3`**

---

## 7. Why This Works

The bucket size is chosen so that the largest possible gap inside a bucket cannot exceed the maximum gap we are looking for. Therefore, a maximum gap must occur between two consecutive non-empty buckets.

Within each bucket, only its minimum and maximum values matter. By scanning the buckets in increasing order and comparing each non-empty bucket's minimum with the previous non-empty bucket's maximum, we find the maximum gap without sorting all the elements.

---

## 8. Complexity Analysis

Let `n` be the number of elements.

### Time Complexity: `O(n)`

- Finding the minimum and maximum: `O(n)`.
- Initializing the bucket arrays: `O(n)`.
- Placing all elements into buckets: `O(n)`.
- Scanning all buckets: `O(n)`.

Overall: **`O(n)`**.

### Space Complexity: `O(n)`

The two bucket arrays use space proportional to the number of buckets, which is at most proportional to `n`.

Overall: **`O(n)`** auxiliary space.

---

## 9. Pattern Recognition

**Main pattern: Bucket Sort + Pigeonhole Principle**

Remember:

- Do not sort the entire array when the problem requires linear time.
- Find the global minimum and maximum first.
- Store only the minimum and maximum of each bucket.
- Ignore empty buckets.
- Calculate gaps between consecutive non-empty buckets.

### Related LeetCode Problems

- [220. Contains Duplicate III](https://leetcode.com/problems/contains-duplicate-iii/) — Bucket-based approach.
- [274. H-Index](https://leetcode.com/problems/h-index/) — Bucket counting approach.
- [179. Largest Number](https://leetcode.com/problems/largest-number/) — Custom sorting comparator.

# 452. Minimum Number of Arrows to Burst Balloons

[LeetCode Problem](https://leetcode.com/problems/minimum-number-of-arrows-to-burst-balloons/)

- **Difficulty:** Medium
- **Topics:** Array, Greedy, Sorting

---

## 1. Problem Statement

You are given a 2D integer array `points`, where `points[i] = [x_start, x_end]` represents the horizontal range of a balloon.

An arrow is shot vertically upward from a position `x` on the x-axis. It bursts a balloon when:

```text
x_start <= x <= x_end
```

One arrow can burst multiple balloons if their ranges overlap. Return the **minimum number of arrows** required to burst all balloons.

## 2. Examples

### Example 1

```text
Input:  points = [[10,16],[2,8],[1,6],[7,12]]
Output: 2
```

Shoot at `x = 6` to burst `[2,8]` and `[1,6]`. Shoot at `x = 11` to burst `[10,16]` and `[7,12]`.

### Example 2

```text
Input:  points = [[1,2],[3,4],[5,6],[7,8]]
Output: 4
```

No balloons overlap, so each needs its own arrow.

### Example 3

```text
Input:  points = [[1,2],[2,3],[3,4],[4,5]]
Output: 2
```

Shoot at `x = 2` to burst `[1,2]` and `[2,3]`, then at `x = 4` to burst `[3,4]` and `[4,5]`.

## 3. Approach: Greedy + Sorting

We want to burst as many balloons as possible with each arrow.

Sort the balloons by their **ending coordinate** in ascending order.

- The balloon that ends earliest gives us the earliest useful position to shoot an arrow.
- Shoot at that balloon's ending coordinate.
- Every later balloon whose start is less than or equal to the arrow position is also burst by the same arrow.
- If a balloon starts after the arrow position, we need another arrow.

Both endpoints count, so balloons that touch at one point can be burst by the same arrow.

Reuse the arrow when:

```python
start <= arrow_position
```

Shoot a new arrow when:

```python
start > arrow_position
```

## 4. Algorithm

1. Sort `points` by ending coordinate (`points[i][1]`).
2. Initialize `arrows = 1`.
3. Set `arrow_position` to the ending coordinate of the first balloon.
4. Traverse the sorted balloons:
   - If `start <= arrow_position`, the current arrow bursts this balloon too.
   - Otherwise, increment `arrows` and update `arrow_position = end`.
5. Return `arrows`.

## 5. Python Code

```python
class Solution:
    def findMinArrowShots(self, points):
        points.sort(key=lambda x: x[1])

        arrows = 1
        arrow_position = points[0][1]

        for start, end in points:
            if start > arrow_position:
                arrows += 1
                arrow_position = end

        return arrows
```

The constraints guarantee at least one balloon, so accessing `points[0]` is safe. Python integers can handle the full coordinate range.

## 6. Dry Run

Input:

```python
points = [[10,16],[2,8],[1,6],[7,12]]
```

### Step 1: Sort by ending coordinate

```python
[[1,6], [2,8], [7,12], [10,16]]
```

### Step 2: Initialize

```text
arrows = 1
arrow_position = 6
```

The first arrow is shot at `x = 6`.

### Step 3: Traverse

| Balloon | Check | Decision | Arrow position | Arrows |
|---|---|---|---:|---:|
| `[1,6]` | First balloon | Burst by first arrow | 6 | 1 |
| `[2,8]` | `2 <= 6` | Same arrow bursts it | 6 | 1 |
| `[7,12]` | `7 > 6` | Shoot a new arrow | 12 | 2 |
| `[10,16]` | `10 <= 12` | Same second arrow bursts it | 12 | 2 |

Final answer:

```text
2
```

## 7. Why This Works

After sorting by ending coordinate, we shoot at the end of the earliest-ending balloon that has not yet been burst.

This greedy choice is optimal:
- The arrow bursts the current balloon.
- Choosing the earliest ending point leaves as much opportunity as possible to burst later balloons with the same arrow.
- Every later balloon starting at or before this point is burst by this arrow.
- A balloon starting after this point cannot be burst by the current arrow, so another arrow is required.

Repeating this process gives the minimum number of arrows.

## 8. Complexity Analysis

Let `n` be the number of balloons.

- **Time Complexity:** `O(n log n)` — sorting takes `O(n log n)` and the traversal takes `O(n)`.
- **Auxiliary Space Complexity:** `O(1)` for the greedy traversal, excluding sorting's internal space. Python's in-place sort may use additional temporary memory.

## 9. Pattern Recognition

**Pattern:** Greedy Interval Scheduling

| Problem | Main idea |
|---|---|
| Merge Intervals (#56) | Sort by start time and merge overlaps |
| Insert Interval (#57) | Insert an interval and merge overlaps |
| Non-overlapping Intervals (#435) | Sort by end time and keep the maximum number of compatible intervals |
| Minimum Number of Arrows (#452) | Sort by end time and shoot one arrow for each new group |

### Important difference: #435 vs #452

- **#435:** Intervals touching at an endpoint are non-overlapping. Keep the next interval when `start >= prev_end`.
- **#452:** A balloon includes both endpoints, so one arrow can burst balloons that touch. Reuse the arrow when `start <= arrow_position`; shoot a new arrow when `start > arrow_position`.

**Memory trick:** Sort by end, shoot at the earliest ending balloon, and reuse that arrow for every next balloon whose start is at or before the arrow position.

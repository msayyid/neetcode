# Bouncing Diagonals

- Difficulty: Medium (estimated)
- Pattern: Matrix Simulation / Direction Tracking / Sorting
- Source: CodeSignal Assessment (Capital One)
- [Similar Public Problem](https://www.fastprep.io/problems/airbnb-bouncing-diagonals)
- Revision priority: High

## Problem Description

Given an n x n square matrix, construct a bouncing diagonal
starting from each element in the leftmost column.

Each diagonal:

1. Starts at (r, 0).
2. Moves diagonally upwards and to the right.
3. Changes direction to down-right upon reaching the top row.
4. Stops after processing the rightmost column.

The weight of a diagonal is the sum of its elements.

Return the starting values sorted by their diagonal weights
in ascending order. If weights are equal, sort by starting value.

## Understanding the Movement

Matrix indices:

```text
        c=0     c=1     c=2     c=3

r=0    (0,0)   (0,1)   (0,2)   (0,3)

r=1    (1,0)   (1,1)   (1,2)   (1,3)

r=2    (2,0)   (2,1)   (2,2)   (2,3)

r=3    (3,0)   (3,1)   (3,2)   (3,3)
```

Important: row indices increase when moving downwards.

- Up-right: `r -= 1`, `c += 1`
- Down-right: `r += 1`, `c += 1`

Example paths:

```text
Starting at (0,0):
(0,0) -> (1,1) -> (2,2) -> (3,3)

Starting at (1,0):
(1,0) -> (0,1) -> (1,2) -> (2,3)

Starting at (2,0):
(2,0) -> (1,1) -> (0,2) -> (1,3)

Starting at (3,0):
(3,0) -> (2,1) -> (1,2) -> (0,3)
```

The column always increases.
Only the direction of the row changes.

## Main Idea

Instead of trying to find a mathematical relationship
between row and column indices, simulate the movement.

Use a boolean flag `reached_top` to remember whether
the current diagonal has reached the top row.

- Initially: `reached_top = False`.
- When `r == 0`: set it to True.
- False: move upwards.
- True: move downwards.
- Always increment the column.

The flag must remain True after leaving the top row.

## Solution

```python
def solution(matrix):
    n = len(matrix)
    res = []

    # Start one diagonal from each row in the leftmost column.
    for i in range(n):

        # Reset variables for each new diagonal.
        r = i
        c = 0
        reached_top = False
        total = 0

        # Traverse one complete diagonal.
        # Stop after processing the rightmost column.
        while c < n:

            # Accumulate the diagonal's weight.
            total += matrix[r][c]

            # Once we reach the top, permanently change direction.
            if r == 0:
                reached_top = True

            # Row indices increase when moving downwards.
            if reached_top:
                r += 1
            else:
                r -= 1

            # Always move right to maintain diagonal movement.
            c += 1

        # Store (weight, starting value).
        # Use i instead of r because r has changed.
        res.append((total, matrix[i][0]))

    # Sort by weight, then by starting value if weights are equal.
    res.sort()

    # Extract the starting values.
    final = []

    for t, v in res:
        final.append(v)

    return final
```

## Walkthrough

```python
matrix = [
    [2, 3, 2],
    [0, 2, 5],
    [1, 0, 1]
]
```

Starting at `(1, 0)`:

| r | c | Value | Total | reached_top | Movement |
|---|---|---|---|---|---|
| 1 | 0 | 0 | 0 | False | Up-right |
| 0 | 1 | 3 | 3 | True | Down-right |
| 1 | 2 | 5 | 8 | True | Down-right |

After this, `c == n`, so the while loop stops.

Append:

```python
res.append((8, 0))
```

After processing all diagonals:

```python
res = [(5, 2), (8, 0), (5, 1)]
```

After sorting:

```python
res = [(5, 1), (5, 2), (8, 0)]
```

Final result:

```python
[1, 2, 0]
```

## Important Implementation Details

### 1. Why use reached_top?

Checking only `r == 0` is insufficient because we need to
remember our direction even after leaving the top row.

`reached_top` represents whether we have EVER reached
the top during the current diagonal.

### 2. Why while c < n?

Reaching the top changes direction; it does not end traversal.

The column determines when traversal ends.
The flag determines which direction we move.

### 3. Why use matrix[i][0] instead of matrix[r][0]?

`r` changes during traversal and may even be outside
the matrix after the final iteration.

`i` always represents the original starting row.

### 4. Why not use a hashmap?

Starting values can be duplicated.

Using starting values as dictionary keys could overwrite
previous diagonals.

A list of tuples preserves every diagonal.

### 5. How does tuple sorting work?

Python sorts tuples by their first element, then by their
second element if the first elements are equal.

```python
res = [(5, 2), (8, 0), (5, 1)]
res.sort()

# [(5, 1), (5, 2), (8, 0)]
```

This automatically satisfies both sorting requirements.

## Complexity

Time: O(n²)

- Outer loop: O(n).
- Inner loop: O(n) per diagonal.
- All diagonal traversals: O(n²).
- Sorting n tuples: O(n log n).
- Extracting results: O(n).

Overall: O(n² + n log n + n) = O(n²).

Auxiliary space: O(n)

- res: O(n).
- final: O(n) output space.
- Python sorting: O(n) worst-case auxiliary space.
- Traversal variables: O(1).

There are exactly n diagonals because we start one
from each row in the leftmost column.

We visit n² cells across all traversals but only store n tuples.

## Pattern Recognition

- Matrix movement → Simulate row and column changes.
- Changing direction at a boundary → Use a direction flag.
- Multiple independent traversals → Reset variables each time.
- Sorting by two criteria → Store tuples.
- Duplicate values → Avoid using them as unique hashmap keys.

## Personal Revision Reminder

I struggled with this problem during the CodeSignal assessment
because I was trying to discover a mathematical pattern
between the row and column indices.

Not every diagonal problem requires r + c or r - c.

For simulation problems, ask:

1. Where do I start?
2. How do my row and column indices change?
3. When does my direction change?
4. When does traversal stop?
5. What state do I need to remember?

The key insight was to use a boolean flag to remember
the current direction.

Reattempt this problem independently without looking
at the solution.
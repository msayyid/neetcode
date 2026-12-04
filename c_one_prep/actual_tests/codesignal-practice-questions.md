# CodeSignal Assessment Revision

Two reconstructed practice problems based on questions 3 and 4 of the completed assessment. These are close public matches, not verified copies of the original assessment. No solutions are included.

## 1. Bouncing Diagonals

- Difficulty: Medium (estimated)
- Topics: Matrix, Simulation, Sorting
- [Public practice problem](https://www.fastprep.io/problems/airbnb-bouncing-diagonals)

### Problem

Given an `n x n` square integer matrix, construct one bouncing diagonal starting from each cell in the leftmost column.

For each diagonal:

1. Start at `(r, 0)`.
2. Move one row up and one column right until reaching the top row.
3. At the top row, change direction to down-right. If the starting cell is already in the top row, begin by moving down-right.
4. Stop when reaching the rightmost column.

The weight of a diagonal is the sum of all the values along its path, including the starting and ending cells.

Return the values in the leftmost column sorted by their diagonal weights in ascending order. If two weights are equal, sort by their starting values in ascending order.

### Example 1

```python
matrix = [
    [2, 3, 2],
    [0, 2, 5],
    [1, 0, 1]
]

# Output: [1, 2, 0]
```

| Start | Coordinates | Values | Weight |
|---|---|---|---:|
| (0, 0) | (0, 0), (1, 1), (2, 2) | 2, 2, 1 | 5 |
| (1, 0) | (1, 0), (0, 1), (1, 2) | 0, 3, 5 | 8 |
| (2, 0) | (2, 0), (1, 1), (0, 2) | 1, 2, 2 | 5 |

The starting values 1 and 2 have equal weights, so 1 comes first.

### Example 2

```python
matrix = [
    [1, 3, 2, 5],
    [3, 2, 5, 0],
    [9, 0, 1, 3],
    [6, 1, 0, 8]
]

# Output: [1, 9, 3, 6]
```

### Example 3

```python
matrix = [
    [4, 2],
    [1, 3]
]

# Output: [1, 4]
```

### Practice constraints

- `2 <= n <= 500`
- `len(matrix) == len(matrix[r]) == n`
- `0 <= matrix[r][c] <= 1000`
- Target time complexity: O(n^2).

### Starter code

```python
def solution(matrix: list[list[int]]) -> list[int]:
    pass
```

---

## 2. Count Suffix Word Pairs

- Difficulty: Medium (estimated)
- Topics: Strings, Pair Counting
- [Public practice problem (Roblox)](https://www.fastprep.io/problems/roblox-solution)
- [Public practice problem (TikTok)](https://www.fastprep.io/problems/tiktok-count-suffix-word-pairs)

### Problem

Given an array of strings `words`, return the number of index pairs `(i, j)` such that `0 <= i < j < len(words)` and at least one of the following is true:

- `words[i] == words[j]`
- `words[i]` ends with `words[j]`.
- `words[j]` ends with `words[i]`.

Count each pair only once, even if multiple conditions are satisfied. Duplicate strings at different indices are separate elements. The order of the two words in the input does not change whether they form a valid pair.

### Example 1

```python
words = ["door", "backdoor", "door", "window"]

# Output: 3
```

The valid index pairs are:

- (0, 1): `backdoor` ends with `door`.
- (0, 2): both words are `door`.
- (1, 2): `backdoor` ends with `door`.

### Example 2

```python
words = ["a", "ba", "cba", "a"]

# Output: 6
```

All six distinct index pairs satisfy the conditions.

### Example 3

```python
words = ["abc", "ab", "bc", "c"]

# Output: 3
```

Valid pairs: (0, 2), (0, 3), (2, 3).

### Example 4

```python
words = ["hello", "world", "python"]

# Output: 0
```

### Example 5

```python
words = ["door", "door", "door"]

# Output: 3
```

Equal words count once per distinct index pair.

### Practice constraints

- `1 <= len(words) <= 100_000`
- `1 <= len(words[i]) <= 10`
- Aim to avoid checking all O(n^2) pairs.

### Starter code

```python
def solution(words: list[str]) -> int:
    pass
```

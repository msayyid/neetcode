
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

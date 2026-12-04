# Count Suffix Word Pairs

- Difficulty: Medium (estimated)
- Pattern: Hashmap / Frequency Counting / String Matching
- Source: CodeSignal Assessment (Capital One)
- [Similar Public Problem](https://www.fastprep.io/problems/tiktok-count-suffix-word-pairs)
- Revision priority: High

## Problem Description

Given an array of strings, count pairs of indices (i, j)
where i < j and:

- Both words are identical, OR
- One word ends with the other word.

Each pair must be counted only once.

The indices must be distinct, not necessarily the values.

Example:

```python
words = ["door", "backdoor", "door", "window"]
```

Valid pairs:

- (0, 1): "door", "backdoor"
- (0, 2): "door", "door"
- (1, 2): "backdoor", "door"

Output: 3

## Constraints

- Number of words: up to 100,000.
- Maximum word length: 10.

These are the constraints of the publicly reported version.

The important observation is that there are many words,
but each individual word is very short.

## Brute Force

Compare every possible pair using endswith().

```python
def solution(words):
    counter = 0

    for i in range(len(words)):
        for j in range(i + 1, len(words)):
            if words[i].endswith(words[j]) or words[j].endswith(words[i]):
                counter += 1

    return counter
```

- Time: O(n² * L)
- Auxiliary space: O(1)

Too slow for 100,000 words.

## Optimised Approach

Instead of comparing every word against every other word,
generate its suffixes and check their frequencies in a hashmap.

Split the problem into two independent categories:

1. Pairs involving words of different lengths.
2. Pairs involving identical words.

## Step 1: Generate Proper Suffixes

A word of length L has L non-empty suffixes,
including the entire word.

```python
word = "backdoor"

for i in range(len(word)):
    print(word[i:])
```

Output:

```text
backdoor
ackdoor
ckdoor
kdoor
door
oor
or
r
```

However, start at index 1 to exclude the entire word.

```python
for i in range(1, len(word)):
    suffix = word[i:]
```

This generates only proper suffixes.

Including the entire word would cause self-pairing
and double counting of identical words.

## Step 2: Count Proper Suffix Pairs

```python
words = ["door", "backdoor", "door"]

my_map = {
    "door": 2,
    "backdoor": 1
}
```

When processing "backdoor", its suffix "door"
exists twice in the hashmap.

Therefore, add 2 to the counter.

No double counting occurs because "door" cannot
generate "backdoor" as a suffix.

Every different-length pair is counted only when
processing the longer word.

## Step 3: Count Identical Word Pairs

Suppose:

```python
words = ["door", "door", "door"]
```

Valid pairs:

```text
(0, 1)
(0, 2)
(1, 2)
```

Invalid pairs:

- (0, 0): Cannot pair an element with itself.
- (1, 0): Same pair as (0, 1).
- (2, 0): Same pair as (0, 2).

The condition i < j ensures each pair is unique.

### Mathematical Formula

```python
pairs = val * (val - 1) // 2
```

- val: Number of identical occurrences.
- val - 1: Number of other occurrences each can pair with.
- Divide by 2 because each pair is counted twice.

| Frequency | Number of pairs |
|---|---:|
| 1 | 0 |
| 2 | 1 |
| 3 | 3 |
| 4 | 6 |
| 5 | 10 |

For 3 identical words:

```text
3 * (3 - 1) = 6

(0, 1), (0, 2)
(1, 0), (1, 2)
(2, 0), (2, 1)

Every pair appears twice.

6 // 2 = 3
```

### Alternative: Incremental Hashmap

Previously used in 1512. Number of Good Pairs.

```python
my_map = {}
counter = 0

for word in words:
    counter += my_map.get(word, 0)
    my_map[word] = my_map.get(word, 0) + 1
```

For three identical words:

```text
First occurrence:  +0
Second occurrence: +1
Third occurrence:  +2

Total: 3
```

Both approaches produce the same result.

Use the mathematical formula when frequencies
have already been calculated.

## Solution

```python
from collections import Counter

def solution(words):

    # Calculate frequencies of all unique words.
    my_map = Counter(words)
    counter = 0

    # Count pairs involving different-length words.
    for word in words:

        # Exclude the entire word to prevent self-pairing
        # and double counting of identical words.
        for i in range(1, len(word)):
            suffix = word[i:]

            # Count every occurrence of the matching suffix.
            if suffix in my_map:
                counter += my_map[suffix]

    # Count identical pairs once per unique word.
    for val in my_map.values():

        # Exclude self-pairing and duplicate pairs.
        counter += val * (val - 1) // 2

    return counter
```

## Walkthrough

```python
words = ["door", "backdoor", "door", "backdoor"]

my_map = {
    "door": 2,
    "backdoor": 2
}
```

Proper suffix pairs:

| Word | Matching suffix | Added |
|---|---|---:|
| door | None | 0 |
| backdoor | door | 2 |
| door | None | 0 |
| backdoor | door | 2 |

Total: 4

Identical word pairs:

```text
door:     2 * 1 // 2 = 1
backdoor: 2 * 1 // 2 = 1
```

Final result: 4 + 1 + 1 = 6

## Complexity

Let:
- n = number of words.
- L = maximum word length.
- u = number of unique words.

Time: O(n * L²) expected.

- Building Counter: O(nL) worst-case string hashing cost.
- Outer loop: O(n).
- Generating suffixes: O(L) per word.
- Slicing and hashing each suffix: O(L).
- Counting identical pairs: O(u).

Since L <= 10, it is effectively O(n) for these constraints.

Auxiliary space: O(u + L).

- Frequency hashmap: O(u) entries referencing existing words.
- Temporary suffix: O(L).
- Other variables: O(1).

With bounded word length, worst-case auxiliary space is O(n).

## Pattern Recognition

- Counting occurrences → Frequency hashmap.
- Large input but short strings → Generate possible matches
  instead of comparing every pair.
- Counting identical pairs → val * (val - 1) // 2.
- Multiple categories of valid pairs → Count separately.
- String slicing inside loops → Account for slicing cost.
- Check constraints before choosing an algorithm.

## Personal Revision Reminder

During the assessment, I understood the problem and
implemented brute force but could not optimise it.

The key insight was noticing the small maximum word length.

Instead of asking:
"Which of these 100,000 words matches my current word?"

Ask:
"What are all the possible shorter words that could
match my current word?"

There are at most 9 proper suffixes to check.

Also remember that the formula for identical pairs
is equivalent to incremental hashmap pair counting.

Related problem:
1512. Number of Good Pairs.

Reattempt independently without looking at the solution.
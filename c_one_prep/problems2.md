# Capital One — CodeSignal GCA Preparation

## Assessment Information

- Company: Capital One UK
- Role: Technology Graduate 2027
- Assessment: CodeSignal General Coding Assessment (GCA)
- Duration: 70 minutes
- Number of questions: 4
- Programming language: Python
- Deadline: 5 December 2026, 8:03 AM GMT
- Planned assessment date: 1–2 December 2026

[Official CodeSignal Practice Environment](https://app.codesignal.com/assessments/practice)

## Preparation Progress

- Main LeetCode problems: 0/32
- Additional revision problems: 0/6
- Original CodeSignal-style problems: 0/4
- Total: 0/42

---

# Part 1 — LeetCode Practice Problems

## Group 1 — Q1: Basic Implementation

Focus: Arrays, strings, basic counting and implementation.

- [ ] [58. Length of Last Word](https://leetcode.com/problems/length-of-last-word/) — Easy
- [ ] [242. Valid Anagram](https://leetcode.com/problems/valid-anagram/) — Easy
- [ ] [724. Find Pivot Index](https://leetcode.com/problems/find-pivot-index/) — Easy
- [ ] [1512. Number of Good Pairs](https://leetcode.com/problems/number-of-good-pairs/) — Easy
- [ ] [2215. Find the Difference of Two Arrays](https://leetcode.com/problems/find-the-difference-of-two-arrays/) — Easy
- [ ] [2224. Minimum Number of Operations to Convert Time](https://leetcode.com/problems/minimum-number-of-operations-to-convert-time/) — Easy

---

## Group 2 — Q2: Data Manipulation

Focus: Hashmaps, sets, string manipulation, counting and array patterns.

- [ ] [1. Two Sum](https://leetcode.com/problems/two-sum/) — Easy
- [ ] [219. Contains Duplicate II](https://leetcode.com/problems/contains-duplicate-ii/) — Easy
- [ ] [49. Group Anagrams](https://leetcode.com/problems/group-anagrams/) — Medium
- [ ] [2023. Number of Pairs of Strings With Concatenation Equal to Target](https://leetcode.com/problems/number-of-pairs-of-strings-with-concatenation-equal-to-target/) — Medium
- [ ] [3034. Number of Subarrays That Match a Pattern I](https://leetcode.com/problems/number-of-subarrays-that-match-a-pattern-i/) — Medium
- [ ] [3101. Count Alternating Subarrays](https://leetcode.com/problems/count-alternating-subarrays/) — Medium
- [ ] [165. Compare Version Numbers](https://leetcode.com/problems/compare-version-numbers/) — Medium

---

## Group 3 — Q3: Matrices and Simulation

Focus: Matrix indexing, traversal, transformations, simulation and boundary conditions.

Priority: Very High

- [ ] [1572. Matrix Diagonal Sum](https://leetcode.com/problems/matrix-diagonal-sum/) — Easy
- [ ] [766. Toeplitz Matrix](https://leetcode.com/problems/toeplitz-matrix/) — Easy
- [ ] [1260. Shift 2D Grid](https://leetcode.com/problems/shift-2d-grid/) — Easy
- [ ] [48. Rotate Image](https://leetcode.com/problems/rotate-image/) — Medium
- [ ] [54. Spiral Matrix](https://leetcode.com/problems/spiral-matrix/) — Medium
- [ ] [73. Set Matrix Zeroes](https://leetcode.com/problems/set-matrix-zeroes/) — Medium
- [ ] [498. Diagonal Traverse](https://leetcode.com/problems/diagonal-traverse/) — Medium
- [ ] [1329. Sort the Matrix Diagonally](https://leetcode.com/problems/sort-the-matrix-diagonally/) — Medium
- [ ] [1861. Rotating the Box](https://leetcode.com/problems/rotating-the-box/) — Medium
- [ ] [289. Game of Life](https://leetcode.com/problems/game-of-life/) — Medium

---

## Group 4 — Q4: Efficient Problem-Solving

Focus: Algorithmic optimisation, prefix sums, sliding windows, efficient counting and intervals.

- [ ] [3. Longest Substring Without Repeating Characters](https://leetcode.com/problems/longest-substring-without-repeating-characters/) — Medium
- [ ] [560. Subarray Sum Equals K](https://leetcode.com/problems/subarray-sum-equals-k/) — Medium
- [ ] [525. Contiguous Array](https://leetcode.com/problems/contiguous-array/) — Medium
- [ ] [2364. Count Number of Bad Pairs](https://leetcode.com/problems/count-number-of-bad-pairs/) — Medium
- [ ] [128. Longest Consecutive Sequence](https://leetcode.com/problems/longest-consecutive-sequence/) — Medium
- [ ] [1854. Maximum Population Year](https://leetcode.com/problems/maximum-population-year/) — Easy
- [ ] [1094. Car Pooling](https://leetcode.com/problems/car-pooling/) — Medium
- [ ] [56. Merge Intervals](https://leetcode.com/problems/merge-intervals/) — Medium
- [ ] [209. Minimum Size Subarray Sum](https://leetcode.com/problems/minimum-size-subarray-sum/) — Medium

---

## Group 5 — Additional Revision Problems

- [ ] [217. Contains Duplicate](https://leetcode.com/problems/contains-duplicate/) — Easy
- [ ] [238. Product of Array Except Self](https://leetcode.com/problems/product-of-array-except-self/) — Medium
- [ ] [567. Permutation in String](https://leetcode.com/problems/permutation-in-string/) — Medium
- [ ] [424. Longest Repeating Character Replacement](https://leetcode.com/problems/longest-repeating-character-replacement/) — Medium
- [ ] [303. Range Sum Query – Immutable](https://leetcode.com/problems/range-sum-query-immutable/) — Easy
- [ ] [875. Koko Eating Bananas](https://leetcode.com/problems/koko-eating-bananas/) — Medium

---

# Part 2 — Original CodeSignal-Style Mock Assessment

These are original practice problems designed to simulate the types of programming tasks that may appear in a CodeSignal General Coding Assessment.

They are NOT actual, leaked or confirmed Capital One assessment questions.

## Mock Assessment Structure

| Question | Problem | Difficulty | Target Time |
|---|---|---|---|
| Q1 | Local Temperature Extremes | Easy | 8 minutes |
| Q2 | Inventory Transaction Log | Easy–Medium | 12 minutes |
| Q3 | Temperature Grid Smoothing | Medium | 20 minutes |
| Q4 | Nearby Pairs With Target Sum | Medium–Hard | 25 minutes |
| — | Final review | — | 5 minutes |
| | Total | | 70 minutes |

## Rules

- Complete the assessment independently.
- Use Python.
- Do not use AI, hints or external solutions.
- Read the constraints carefully.
- Test meaningful edge cases.
- Submit working solutions before attempting further optimisation.
- Avoid spending too much time on a single question.

---

# Q1. Local Temperature Extremes

**Difficulty:** Easy

**Target time:** 5–8 minutes

**Status:** Not completed

## Problem Description

You are given an integer array `temperatures`, representing temperature measurements recorded throughout a day.

A measurement is considered an extreme if it is:

- Strictly greater than both of its immediate neighbours; or
- Strictly smaller than both of its immediate neighbours.

The first and last measurements cannot be extremes.

Return the total number of extreme measurements.

## Example 1

**Input:**

```python
temperatures = [2, 5, 3, 8, 8, 1]
```

**Output:**

```python
2
```

**Explanation:**

- `5` is a local maximum because it is greater than both `2` and `3`.
- `3` is a local minimum because it is smaller than both `5` and `8`.
- Neither occurrence of `8` is a strict local maximum because they are equal to each other.

There are two extreme measurements.

## Example 2

**Input:**

```python
temperatures = [1, 2, 3, 4]
```

**Output:**

```python
0
```

## Example 3

**Input:**

```python
temperatures = [5, 1, 5, 1, 5]
```

**Output:**

```python
3
```

## Constraints

- `1 <= len(temperatures) <= 100000`
- `-1000 <= temperatures[i] <= 1000`

## Starter Code

```python
def solution(temperatures):
    pass
```

## My Solution

```python

```

## Review

- Time taken:
- Solved independently:
- Time complexity:
- Space complexity:
- Mistakes:
- Important observations:
- Needs further revision:

---

# Q2. Inventory Transaction Log

**Difficulty:** Easy–Medium

**Target time:** 10–15 minutes

**Status:** Not completed

## Problem Description

A warehouse initially has no products in stock.

You are given a list of strings representing transactions.

Each transaction follows one of three formats:

### ADD

```text
ADD product quantity
```

Increase the stock of the specified product by the given quantity.

### REMOVE

```text
REMOVE product quantity
```

Decrease the stock of the specified product by the given quantity.

If insufficient stock exists, ignore the entire transaction.

### CHECK

```text
CHECK product
```

Record the current stock of the specified product.

A product that has never been added has zero stock.

Return an array containing the results of all `CHECK` transactions in the order they occurred.

## Example 1

**Input:**

```python
transactions = [
    "ADD apple 10",
    "ADD banana 5",
    "REMOVE apple 3",
    "CHECK apple",
    "REMOVE banana 8",
    "CHECK banana",
    "CHECK orange"
]
```

**Output:**

```python
[7, 5, 0]
```

**Explanation:**

| Transaction | Result |
|---|---|
| ADD apple 10 | Apple stock becomes 10 |
| ADD banana 5 | Banana stock becomes 5 |
| REMOVE apple 3 | Apple stock becomes 7 |
| CHECK apple | Record 7 |
| REMOVE banana 8 | Ignored because only 5 bananas exist |
| CHECK banana | Record 5 |
| CHECK orange | Record 0 |

The recorded results are `[7, 5, 0]`.

## Example 2

**Input:**

```python
transactions = [
    "ADD milk 3",
    "ADD milk 4",
    "REMOVE milk 7",
    "CHECK milk"
]
```

**Output:**

```python
[0]
```

**Explanation:**

The stock of milk increases to 7 and then decreases to 0.

## Constraints

- `1 <= len(transactions) <= 100000`
- Quantities are positive integers.
- All transactions are correctly formatted.

## Starter Code

```python
def solution(transactions):
    pass
```

## My Solution

```python

```

## Review

- Time taken:
- Solved independently:
- Time complexity:
- Space complexity:
- Mistakes:
- Important observations:
- Needs further revision:

---

# Q3. Temperature Grid Smoothing

**Difficulty:** Medium

**Target time:** 15–20 minutes

**Status:** Not completed

## Problem Description

You are given an `m × n` matrix `grid` containing non-negative integer temperature measurements.

For every cell, calculate the average of its original value and the values of its existing immediate neighbours:

- Above.
- Below.
- Left.
- Right.

Diagonal neighbours are not included.

Only neighbours that exist within the boundaries of the matrix should be included.

Round the average down to the nearest integer.

All calculations must use the original grid rather than previously updated values.

Return the resulting matrix.

## Example 1

**Input:**

```python
grid = [
    [2, 4, 6],
    [8, 10, 12]
]
```

**Output:**

```python
[
    [4, 5, 7],
    [6, 8, 9]
]
```

**Explanation:**

For the top-left cell:

```text
Original value:    2
Right neighbour:   4
Bottom neighbour:  8
```

The average is:

```python
(2 + 4 + 8) // 3 = 4
```

For the top-middle cell:

```text
Original value:    4
Left neighbour:    2
Right neighbour:   6
Bottom neighbour: 10
```

The average is:

```python
(4 + 2 + 6 + 10) // 4 = 5
```

The same rules are applied to every cell using the original matrix.

## Example 2

**Input:**

```python
grid = [[10]]
```

**Output:**

```python
[[10]]
```

**Explanation:**

The only cell has no neighbours, so its value remains unchanged.

## Example 3

**Input:**

```python
grid = [[2, 4, 6]]
```

**Output:**

```python
[[3, 4, 5]]
```

## Constraints

- `1 <= m, n <= 500`
- `0 <= grid[i][j] <= 10000`

## Starter Code

```python
def solution(grid):
    pass
```

## My Solution

```python

```

## Review

- Time taken:
- Solved independently:
- Time complexity:
- Space complexity:
- Mistakes:
- Important observations:
- Needs further revision:

---

# Q4. Nearby Pairs With Target Sum

**Difficulty:** Medium–Hard

**Target time:** 20–25 minutes

**Status:** Not completed

## Problem Description

You are given an integer array `nums` and two integers `target` and `k`.

Return the number of pairs of indices `(i, j)` satisfying all three of the following conditions:

1. `i < j`
2. `nums[i] + nums[j] == target`
3. `j - i <= k`

Different pairs of indices are counted separately, even if their values are identical.

## Example 1

**Input:**

```python
nums = [1, 3, 1, 3]
target = 4
k = 2
```

**Output:**

```python
3
```

**Explanation:**

The valid pairs are:

| Pair | Values | Sum | Distance |
|---|---|---|---|
| (0, 1) | 1, 3 | 4 | 1 |
| (1, 2) | 3, 1 | 4 | 1 |
| (2, 3) | 1, 3 | 4 | 1 |

The pair `(0, 3)` also has a sum of 4, but its distance is 3, which is greater than `k`.

Therefore, there are three valid pairs.

## Example 2

**Input:**

```python
nums = [2, 2, 2, 2]
target = 4
k = 1
```

**Output:**

```python
3
```

**Explanation:**

The valid pairs are:

- `(0, 1)`
- `(1, 2)`
- `(2, 3)`

Although other pairs also have a sum of 4, their index distances are greater than 1.

## Example 3

**Input:**

```python
nums = [1, 2, 3]
target = 10
k = 2
```

**Output:**

```python
0
```

## Constraints

- `1 <= len(nums) <= 200000`
- `-10**9 <= nums[i] <= 10**9`
- `-2 * 10**9 <= target <= 2 * 10**9`
- `1 <= k <= len(nums)`

## Starter Code

```python
def solution(nums, target, k):
    pass
```

## My Solution

```python

```

## Review

- Time taken:
- Solved independently:
- Time complexity:
- Space complexity:
- Mistakes:
- Important observations:
- Needs further revision:

---

# Part 3 — Preparation Schedule

## Thursday, 26 November — Arrays and Hashmaps

- [ ] 1512. Number of Good Pairs
- [ ] 2023. Number of Pairs of Strings With Concatenation Equal to Target
- [ ] 3034. Number of Subarrays That Match a Pattern I
- [ ] 3101. Count Alternating Subarrays
- [ ] 1260. Shift 2D Grid

Target: 2–3 problems, since preparation begins late in the evening.

---

## Friday, 27 November — Matrix Fundamentals

- [ ] 1572. Matrix Diagonal Sum
- [ ] 766. Toeplitz Matrix
- [ ] 1260. Shift 2D Grid
- [ ] 48. Rotate Image
- [ ] 54. Spiral Matrix

Target: 4–5 problems.

---

## Saturday, 28 November — Matrix Transformations and Simulation

- [ ] 73. Set Matrix Zeroes
- [ ] 498. Diagonal Traverse
- [ ] 1329. Sort the Matrix Diagonally
- [ ] 1861. Rotating the Box
- [ ] 289. Game of Life

Target: 4–5 problems.

---

## Sunday, 29 November — Algorithmic Optimisation

- [ ] 560. Subarray Sum Equals K
- [ ] 525. Contiguous Array
- [ ] 2364. Count Number of Bad Pairs
- [ ] 128. Longest Consecutive Sequence
- [ ] 209. Minimum Size Subarray Sum
- [ ] 1094. Car Pooling

Target: 5–6 problems.

---

## Monday, 30 November — Full Mock Assessment

- [ ] Q1. Local Temperature Extremes
- [ ] Q2. Inventory Transaction Log
- [ ] Q3. Temperature Grid Smoothing
- [ ] Q4. Nearby Pairs With Target Sum
- [ ] Review all solutions
- [ ] Analyse mistakes
- [ ] Identify weak topics
- [ ] Practise behavioural interview questions

Total assessment time: 70 minutes.

---

## Tuesday, 1 December — Light Revision

- [ ] Revisit previously difficult problems
- [ ] Revise Python data structures
- [ ] Revise matrix indexing and boundary conditions
- [ ] Revise common implementation mistakes
- [ ] Practise using the official CodeSignal environment

Target: 3–4 revision problems.

Possible actual assessment day.

---

## Wednesday, 2 December — Alternative Assessment Day

- [ ] Complete the actual CodeSignal assessment independently
- [ ] Prepare for the On-Demand Interview
- [ ] Prepare for the Virtual Job Tryout

---

## Thursday–Friday, 3–4 December — Buffer

- [ ] Complete any remaining assessments
- [ ] Confirm all assessments have been submitted

Final deadline: Saturday, 5 December 2026, at 8:03 AM GMT.

---

# Part 4 — Mock Assessment Review

## Results

| Question | Solved | Time Taken | Time Complexity | Space Complexity |
|---|---|---|---|---|
| Q1 | | | | |
| Q2 | | | | |
| Q3 | | | | |
| Q4 | | | | |

## Overall Performance

- Questions solved independently: /4
- Total time taken:
- Correctness:
- Implementation speed:
- Code readability:
- Time management:
- Edge cases missed:
- Topics requiring revision:

## Mistakes and Lessons Learned

### Mistake 1

- Problem:
- What went wrong:
- Why it happened:
- How to avoid it next time:

### Mistake 2

- Problem:
- What went wrong:
- Why it happened:
- How to avoid it next time:

### Mistake 3

- Problem:
- What went wrong:
- Why it happened:
- How to avoid it next time:

## Final Revision Checklist

- [ ] Arrays and strings
- [ ] Hashmaps and sets
- [ ] Frequency counting
- [ ] Counting pairs
- [ ] Two pointers
- [ ] Fixed-size sliding window
- [ ] Variable-size sliding window
- [ ] Prefix sums
- [ ] Difference arrays
- [ ] Sorting and intervals
- [ ] Matrix indexing
- [ ] Matrix traversal
- [ ] Matrix rotation
- [ ] Matrix diagonals
- [ ] Matrix boundary conditions
- [ ] Grid simulation
- [ ] Time and space complexity
- [ ] Python built-in data structures
- [ ] Edge cases
- [ ] Time management

---

# Main Objective

The objective is not to memorise solutions or complete as many problems as possible.

The objective is to develop the ability to:

- Understand unfamiliar problem descriptions.
- Recognise reusable algorithmic patterns.
- Develop solutions independently.
- Translate ideas into correct Python code.
- Identify and handle edge cases.
- Improve inefficient algorithms.
- Work accurately under time pressure.

Understanding 20–25 problems thoroughly is more valuable than rushing through all 38 without understanding them.
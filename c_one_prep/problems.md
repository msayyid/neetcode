# Capital One CodeSignal Practice Problems (C1–C8)

LeetCode-style write-ups of questions candidates reported from Capital One's CodeSignal General Coding Assessment that have no LeetCode equivalent.

- **C1–C3** are based on detailed candidate reports.
- **C4–C8** are reconstructed from short descriptions, so the real wording may differ.

Practise them in Python with a timer and no look-ups, the same as the real test.

| # | Problem | Difficulty | Slot | Suggested time |
|---|---|---|---|---|
| C1 | Latest Departure | Easy | Q1–Q2 | 8 min |
| C2 | Matrix Commands | Medium | Q3 | 20 min |
| C3 | Match-3 With Gravity | Medium | Q3 | 20 min |
| C4 | Diagonal Pop | Medium | Q3 | 20 min |
| C5 | Tetris Drop | Medium | Q3 | 20 min |
| C6 | Zigzag Skyline | Hard | Q4 | 30 min |
| C7 | Segments After Demolition | Medium | Q4 | 25 min |
| C8 | Maximum Valid Expression | Medium | Q4 | 25 min |

---

## C1. Latest Departure

**Difficulty:** Easy · **Slot:** Q1–Q2

You are given a list of train departure times `departures` and the current time `now`. Every time is a string in `"HH:MM"` 24-hour format.

Return the latest departure time that is **not after** `now`. If every departure is after `now`, return `"-1"`.

**Example 1**

```
Input:  departures = ["08:15", "12:40", "09:05", "12:41"], now = "12:40"
Output: "12:40"
```

**Example 2**

```
Input:  departures = ["10:00"], now = "09:59"
Output: "-1"
```

**Constraints**

- `1 <= departures.length <= 1000`
- All times are valid `"HH:MM"` strings.

```python
def solution(departures: list[str], now: str) -> str:
    pass
```

---

## C2. Matrix Commands

**Difficulty:** Medium · **Slot:** Q3

You are given an `m x n` integer matrix and a list of string commands. Apply the commands in order and return the final matrix.

| Command | Effect |
|---|---|
| `"swapRows r1 r2"` | Swap rows `r1` and `r2`. |
| `"swapCols c1 c2"` | Swap columns `c1` and `c2`. |
| `"reverseRow r"` | Reverse the elements of row `r`. |
| `"reverseCol c"` | Reverse the elements of column `c` (top becomes bottom). |
| `"rotate"` | Rotate the whole matrix 90° clockwise. The matrix may not be square, so its dimensions can change. |

**Example**

```
Input:  matrix   = [[1,2,3],
                    [4,5,6]]
        commands = ["swapRows 0 1", "reverseRow 0", "rotate"]

Output: [[1,6],
         [2,5],
         [3,4]]
```

**Explanation**

```
swapRows 0 1  ->  [[4,5,6],[1,2,3]]
reverseRow 0  ->  [[6,5,4],[1,2,3]]
rotate        ->  [[1,6],[2,5],[3,4]]
```

**Constraints**

- `1 <= m, n <= 100`
- `1 <= commands.length <= 1000`
- Indices are always valid for the matrix's current shape.

```python
def solution(matrix: list[list[int]], commands: list[str]) -> list[list[int]]:
    pass
```

---

## C3. Match-3 With Gravity

**Difficulty:** Medium · **Slot:** Q3

You are given an `R x C` board. Each cell is either an uppercase letter or `'.'` (empty). No letter starts with an empty cell below it.

Repeat these rounds until nothing changes:

1. Mark every cell that is part of a horizontal or vertical run of **3 or more** identical letters. Mark all runs at the same time.
2. If nothing is marked, stop.
3. Set every marked cell to `'.'`.
4. Apply gravity: in each column, letters fall down to fill the empty cells, keeping their order.

Return the final board.

**Example**

```
Input:  board = ["A..",
                 "BBB",
                 "ACD",
                 "ACD"]

Output: ["...",
         "...",
         ".CD",
         ".CD"]
```

**Explanation**

```
Round 1: row 1 "BBB" is removed. After gravity:
         ["...", "A..", "ACD", "ACD"]

Round 2: column 0 now has "AAA" in rows 1-3, so it is removed:
         ["...", "...", ".CD", ".CD"]

Round 3: no runs, so stop.
```

**Constraints**

- `1 <= R, C <= 50`

```python
def solution(board: list[str]) -> list[str]:
    pass
```

> Related: LeetCode 723 *Candy Crush* (Premium) uses the same idea with numbers.

---

## C4. Diagonal Pop *(reconstructed)*

**Difficulty:** Medium · **Slot:** Q3

You are given an `R x C` grid of non-negative integers and a list of moves, where each move is `[r, c]`. Process the moves in order:

- If `grid[r][c] == 0`, do nothing.
- Otherwise let `v = grid[r][c]`. Pop that cell and every cell connected to it through **diagonal** neighbours that also holds `v`, and set them all to `0`. Connections chain: a popped cell's diagonal neighbours with value `v` pop too.

Return the grid after all moves.

**Example**

```
Input:  grid  = [[1,2,1],
                 [2,1,2],
                 [1,2,3]]
        moves = [[1,1]]

Output: [[0,2,0],
         [2,0,2],
         [0,2,3]]
```

**Explanation:** the centre is `1`. Its diagonal neighbours `(0,0)`, `(0,2)` and `(2,0)` are also `1`, so all four pop. `(2,2)` is `3`, so it stays.

**Constraints**

- `1 <= R, C <= 100`
- `1 <= moves.length <= 1000`

```python
def solution(grid: list[list[int]], moves: list[list[int]]) -> list[list[int]]:
    pass
```

---

## C5. Tetris Drop *(reconstructed)*

**Difficulty:** Medium · **Slot:** Q3

You are given an `n x m` binary matrix `field` (`1` = filled) and a `3 x 3` binary matrix `figure`.

You drop the figure straight down with its left edge at column `c`, so it covers columns `c` to `c + 2`. It starts with its top row at row `0`. It keeps moving down one row as long as all of its `1`-cells stay inside the field and sit on `0`-cells. It stops when the next move would be blocked. If the figure doesn't fit at row `0`, that column isn't valid.

Return the **smallest** `c` such that, after the figure lands, at least one row of the field is completely filled with `1`s. Return `-1` if no column works.

**Example**

```
Input:  field  = [[0,0,0],
                  [0,0,0],
                  [0,0,0],
                  [1,0,0],
                  [1,1,0]]
        figure = [[0,0,1],
                  [0,1,1],
                  [0,0,1]]

Output: 0
```

**Explanation:** only `c = 0` is possible. The figure falls until its top row is at row `2`. After it lands, rows `3` and `4` are both `[1,1,1]`.

**Constraints**

- `3 <= n, m <= 100`

```python
def solution(field: list[list[int]], figure: list[list[int]]) -> int:
    pass
```

---

## C6. Zigzag Skyline *(reconstructed)*

**Difficulty:** Hard · **Slot:** Q4

You are given an integer array `heights`. The skyline is **zigzag** if neighbouring heights strictly alternate between going up and going down:

```
h0 < h1 > h2 < h3 > ...    or    h0 > h1 < h2 > h3 < ...
```

In one edit you can change any single height to any integer. Return the minimum number of edits needed to make the skyline zigzag.

**Example 1**

```
Input:  heights = [3,3,3,3]
Output: 2
Explanation: for example, change it to [3,5,3,5].
```

**Example 2**

```
Input:  heights = [1,3,2,4]
Output: 0
```

**Constraints**

- `1 <= heights.length <= 10^5`
- `1 <= heights[i] <= 10^9`

```python
def solution(heights: list[int]) -> int:
    pass
```

> Related: LeetCode 1144 *Decrease Elements To Make Array Zigzag* (counts decrements instead of edits).

---

## C7. Segments After Demolition *(reconstructed)*

**Difficulty:** Medium · **Slot:** Q4

There are `n` houses in a row at positions `0` to `n - 1`, all standing. You are given an array `queries`, where `queries[i]` is the position of the house demolished at step `i`. Each position is demolished at most once.

After each demolition, record the number of **segments**, meaning maximal groups of consecutive standing houses. Return the list of counts.

**Example**

```
Input:  n = 5, queries = [2, 0, 4, 1]
Output: [2, 2, 2, 1]
```

**Explanation**

```
Demolish 2  ->  [1,1,0,1,1]  ->  2 segments
Demolish 0  ->  [0,1,0,1,1]  ->  2 segments
Demolish 4  ->  [0,1,0,1,0]  ->  2 segments
Demolish 1  ->  [0,0,0,1,0]  ->  1 segment
```

**Constraints**

- `1 <= n <= 10^5`
- `1 <= queries.length <= n`
- Aim for O(1) per query.

```python
def solution(n: int, queries: list[int]) -> list[int]:
    pass
```

> Related: LeetCode 2382 *Maximum Segment Sum After Removals* (harder).

---

## C8. Maximum Valid Expression *(reconstructed)*

**Difficulty:** Medium · **Slot:** Q4

You are given a string `s` made of digits and the characters `'+'` and `'-'`.

A **valid expression** is a contiguous substring of `s` that:

- starts and ends with a digit, and
- never has two operators next to each other.

Numbers can have several digits, and leading zeros are allowed. Return the maximum value of any valid expression, evaluated left to right.

**Example**

```
Input:  s = "1-23+4"
Output: 27
```

**Explanation**

```
"23+4"    = 27   <- maximum
"1-23+4"  = -18
"3+4"     = 7
"23"      = 23
"-23"     -> not valid (starts with an operator)
```

**Constraints**

- `1 <= s.length <= 300`
- `s` contains at least one digit.

```python
def solution(s: str) -> int:
    pass
```
def solution(matrix):
    n = len(matrix)

    res = []

    # start one diagonal from each row in the leftmost column
    for i in range(n):

        # reset everyting for each new diagonal
        r = i # starting new row
        c = 0 # always start from the leftmost column

        reached_top = False
        total = 0

        # traverse one complete bouncing diagonal
        # stop after processing the rightmost column
        while c < n:

            # add the current cell's value to diagonal's weight
            total += matrix[r][c]

            # once we reach the top, change direction permanently
            # the flag remains true for the rest of this diagonal
            if r == 0:
                reached_top = True

            # matrix row indices increase as we move downwards
            if reached_top:
                r += 1 # move down
            else:
                r -= 1 # move up

            # regardless of vertical direction, always move right
            # changing both r and c creates diagonal movement
            c += 1

        # one complete diagonal has now been processed
        # use i instead of r because r has changed during the traversal
        # while i still represents the original starting row

        # store (weight, starting value) as a tuple
        # a list preserves duplicates, unlike dict keys
        res.append((total, matrix[i][0]))

    # sort tuples in ascending order:
    # 1. by diagonal weight (total)
    # 2. by starting value if the weights are equal
    res.sort()
    final = []
    for t, v in res:
        final.append(v)
    return final


test_cases = [
    # Test 1: Original example with equal weights
    (
        [
            [2, 3, 2],
            [0, 2, 5],
            [1, 0, 1]
        ],
        [1, 2, 0]
    ),

    # Test 2: Larger matrix with different weights
    (
        [
            [1, 3, 2, 5],
            [3, 2, 5, 0],
            [9, 0, 1, 3],
            [6, 1, 0, 8]
        ],
        [1, 9, 3, 6]
    ),

    # Test 3: Small matrix with equal diagonal weights
    (
        [
            [1, 2],
            [3, 4]
        ],
        [1, 3]
    ),

    # Test 4: Smaller weight belongs to the second row
    (
        [
            [4, 0],
            [1, 9]
        ],
        [1, 4]
    ),

    # Test 5: Duplicate starting values
    (
        [
            [2, 3, 4],
            [2, 5, 6],
            [1, 8, 9]
        ],
        [1, 2, 2]
    ),

    # Test 6: All zeros
    (
        [
            [0, 0, 0],
            [0, 0, 0],
            [0, 0, 0]
        ],
        [0, 0, 0]
    ),

    # Test 7: Reverse starting order
    (
        [
            [3, 0],
            [1, 2]
        ],
        [1, 3]
    ),

    # Test 8: Only the starting column contains nonzero values
    (
        [
            [1, 0, 0, 0],
            [2, 0, 0, 0],
            [3, 0, 0, 0],
            [4, 0, 0, 0]
        ],
        [1, 2, 3, 4]
    ),

    # Test 9: Larger 5x5 matrix
    (
        [
            [1, 8, 1, 2, 9],
            [7, 2, 9, 4, 0],
            [3, 6, 5, 1, 8],
            [9, 1, 4, 0, 2],
            [2, 7, 0, 3, 6]
        ],
        [1, 3, 2, 9, 7]
    ),

    # Test 10: All starting values are identical
    (
        [
            [5, 1, 8, 0],
            [5, 3, 0, 2],
            [5, 7, 1, 9],
            [5, 4, 6, 3]
        ],
        [5, 5, 5, 5]
    )
]

# Run all test cases
passed = 0

for i, (matrix, expected) in enumerate(test_cases, 1):
    result = solution(matrix)

    if result == expected:
        print(f"Test {i}: PASSED")
        passed += 1
    else:
        print(f"Test {i}: FAILED")
        print(f"  Expected: {expected}")
        print(f"  Got:      {result}")

print(f"\nPassed {passed}/{len(test_cases)} test cases")
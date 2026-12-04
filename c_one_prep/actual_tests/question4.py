from collections import Counter

def solution(words):

    # Store the frequency of each unique word.
    my_map = Counter(words)
    counter = 0

    # STEP 1: Count pairs involving different-length words.
    for word in words:

        # Generate proper suffixes, excluding the entire word.
        # Starting at 0 would include the word itself,
        # causing self-pairing and double counting.
        #
        # Example: "door" -> "oor", "or", "r"
        for i in range(1, len(word)):
            suffix = word[i:]

            # Every occurrence of this suffix forms a valid pair.
            # Example: if "door" occurs twice, "backdoor"
            # forms two valid pairs with those occurrences.
            if suffix in my_map:
                counter += my_map[suffix]

            # No double counting occurs here because a shorter
            # word cannot contain the longer word as its suffix.

    # STEP 2: Count pairs involving identical words.
    # Iterate through each unique word's frequency only once.
    for val in my_map.values():

        # Pairs must have distinct indices, with i < j.
        # (0, 1) and (1, 0) represent the same pair.
        #
        # val * (val - 1):
        # Each occurrence can pair with every other occurrence,
        # excluding itself.
        #
        # Divide by 2 because each pair is counted twice.
        #
        # Example: 3 identical words
        # Valid pairs: (0, 1), (0, 2), (1, 2)
        # 3 * (3 - 1) // 2 = 3
        counter += val * (val - 1) // 2

    return counter

test_cases = [
    # Test 1: Single word - cannot form a pair
    (["backdoor"], 0),

    # Test 2: Two identical words
    (["door", "door"], 1),

    # Test 3: Three identical words
    (["door", "door", "door"], 3),

    # Test 4: Five identical words
    (["a", "a", "a", "a", "a"], 10),

    # Test 5: Simple suffix
    (["door", "backdoor"], 1),

    # Test 6: Suffix appears before the longer word
    (["backdoor", "door"], 1),

    # Test 7: No matching pairs
    (["hello", "world", "python"], 0),

    # Test 8: Identical words and proper suffixes
    (["door", "backdoor", "door"], 3),

    # Test 9: Multiple duplicates of different lengths
    (["door", "backdoor", "door", "backdoor"], 6),

    # Test 10: Multiple nested suffixes
    (["a", "ba", "cba", "dcba"], 6),

    # Test 11: Nested suffixes with duplicates
    (["a", "ba", "cba", "a"], 6),

    # Test 12: Prefixes should not count as suffixes
    (["abc", "ab", "a"], 0),

    # Test 13: Mixture of valid and invalid pairs
    (["abc", "ab", "bc", "c"], 3),

    # Test 14: Multiple independent suffix groups
    (["cat", "wildcat", "dog", "bulldog", "cat"], 4),

    # Test 15: Larger mixture of duplicates and suffixes
    (["a", "a", "ba", "ba", "cba", "xyz"], 10),
]

passed = 0

for i, (words, expected) in enumerate(test_cases, 1):
    result = solution(words)

    if result == expected:
        print(f"Test {i}: PASSED")
        passed += 1
    else:
        print(f"Test {i}: FAILED")
        print(f"  Input:    {words}")
        print(f"  Expected: {expected}")
        print(f"  Got:      {result}")

print(f"\nPassed {passed}/{len(test_cases)} test cases")



from time import perf_counter

large_test_cases = [
    # 100,000 identical words
    (["door"] * 100_000, 4_999_950_000),

    # Every possible pair is valid:
    # identical words or suffix matches
    (["door"] * 50_000 + ["backdoor"] * 50_000,
     4_999_950_000),

    # Two independent groups of identical words
    (["cat"] * 50_000 + ["dog"] * 50_000,
     2_499_950_000),
]

for i, (words, expected) in enumerate(large_test_cases, 1):
    start = perf_counter()
    result = solution(words)
    elapsed = perf_counter() - start

    print(f"\nPerformance Test {i}")
    print(f"Input size: {len(words):,}")
    print(f"Expected:   {expected:,}")
    print(f"Result:     {result:,}")
    print(f"Passed:     {result == expected}")
    print(f"Time:       {elapsed:.4f} seconds")
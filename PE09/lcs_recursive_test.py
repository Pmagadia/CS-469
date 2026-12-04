"""Quick test of how a plain recursive LCS holds up as the strings get longer."""

import time

from longest_common_subseq import LCSClass


def lcs_recursive(x, y):
    # base case: if either string runs out, nothing left to match
    if x == "" or y == "":
        return 0
    # last letters match, count it and drop it from both
    if x[-1] == y[-1]:
        return lcs_recursive(x[:-1], y[:-1]) + 1
    # no match, try dropping the last letter from each one and keep the better
    return max(lcs_recursive(x[:-1], y), lcs_recursive(x, y[:-1]))


for n in (8, 10, 12, 13):
    # strings with no letters in common, so every step has to branch both ways
    x = ("ab" * n)[:n]
    y = ("cd" * n)[:n]

    start = time.perf_counter()
    lcs_recursive(x, y)
    recursive_time = time.perf_counter() - start

    start = time.perf_counter()
    LCSClass().find(x, y)
    dp_time = time.perf_counter() - start

    print(n, "letters - recursive:", round(recursive_time, 4), "s   DP:", round(dp_time, 6), "s")
# ⚔️ Pattern signal sheet

> Your own map from **clues in a problem → the pattern to try**. Grows every phase (after each post-mortem: "what clue should have told me?").
> In an interview with a never-seen problem, run down this sheet during step 5 of the battle drill (BOTTLENECK).

## From the constraints
| n is about… | Target Big-O | Usually means |
|---|---|---|
| ≤ 20 | O(2ⁿ) / O(n!) | backtracking, bitmask |
| ≤ 500 | O(n³) | 3 nested loops, interval DP |
| ≤ 10⁴ | O(n²) | 2 loops, 2-D DP |
| ≤ 10⁶ | O(n log n) or O(n) | sorting, heap, binary search, hashing, two pointers |
| ≥ 10⁹ (a value, not a length) | O(log n) | binary search on the answer, math |

## From the wording
| Clue | Try first | Look-alike (and the difference) |
|---|---|---|
| _filled in as we learn_ | | |

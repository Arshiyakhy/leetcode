# LeetCode 150 blind 

Personal archive of LeetCode problems I've solved, organized by topic, with notes for review.

## Structure

```
leetcode/
├── arrays/
├── dp/
├── graphs/
├── trees/
├── two-pointers/
├── sliding-window/
├── backtracking/
├── linked-list/
├── stacks-queues/
├── binary-search/
├── greedy/
└── heaps/
```

Each problem lives in its own folder: `<topic>/<number>-<slug>/` containing `solution.py` and `README.md`.

## Index

<!-- index:start -->
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/overview-dark.svg">
  <img alt="Overview of solved problems by difficulty and topic" src="assets/overview-light.svg" width="100%">
</picture>

### Arrays & hashing

| # | Problem | Difficulty | Pattern | Time | Space |
| --: | :-- | :-- | :-- | :-: | :-: |
| 1 | [Two Sum](arrays/0001-two-sum) | 🟢&nbsp;Easy | Seen-it-before hash map | O(n) | O(n) |
| 36 | [Valid Sudoku](arrays/0036-valid-sudoku) | 🟡&nbsp;Medium | One set per row, column and box | O(1) | O(1) |
| 49 | [Group Anagrams](arrays/0049-group-anagrams) | 🟡&nbsp;Medium | Letter-count signature as key | O(n · m) | O(n · m) |
| 128 | [Longest Consecutive Sequence](arrays/0128-longest-consecutive-sequence) | 🟡&nbsp;Medium | Only count from sequence starts | O(n) | O(n) |
| 217 | [Contains Duplicate](arrays/0217-contains-duplicate) | 🟢&nbsp;Easy | Seen-it-before hash set | O(n) | O(n) |
| 238 | [Product of Array Except Self](arrays/0238-product-of-array-except-self) | 🟡&nbsp;Medium | Prefix × suffix products | O(n) | O(1) extra |
| 242 | [Valid Anagram](arrays/0242-valid-anagram) | 🟢&nbsp;Easy | Count up, count down | O(n) | O(1) |
| 347 | [Top K Frequent Elements](arrays/0347-top-k-frequent-elements) | 🟡&nbsp;Medium | Bucket sort by frequency | O(n) | O(n) |

### Two pointers

| # | Problem | Difficulty | Pattern | Time | Space |
| --: | :-- | :-- | :-- | :-: | :-: |
| 11 | [Container With Most Water](two-pointers/0011-container-with-most-water) | 🟡&nbsp;Medium | Move the shorter wall inward | O(n) | O(1) |
| 15 | [3Sum](two-pointers/0015-3sum) | 🟡&nbsp;Medium | Sort, fix one, two pointers | O(n²) | O(1) extra |
| 125 | [Valid Palindrome](two-pointers/0125-valid-palindrome) | 🟢&nbsp;Easy | Clean, then compare ends | O(n) | O(n) |
| 167 | [Two Sum II - Input Array Is Sorted](two-pointers/0167-two-sum-ii-input-array-is-sorted) | 🟡&nbsp;Medium | Squeeze from both ends | O(n) | O(1) |

### Sliding window

| # | Problem | Difficulty | Pattern | Time | Space |
| --: | :-- | :-- | :-- | :-: | :-: |
| 3 | [Longest Substring Without Repeating Characters](sliding-window/0003-longest-substring-without-repeating-characters) | 🟡&nbsp;Medium | Grow right, shrink left on repeat | O(n) | O(min(n, Σ)) |
| 121 | [Best Time to Buy and Sell Stock](sliding-window/0121-best-time-to-buy-and-sell-stock) | 🟢&nbsp;Easy | Track the lowest price so far | O(n) | O(1) |

### Stack

| # | Problem | Difficulty | Pattern | Time | Space |
| --: | :-- | :-- | :-- | :-: | :-: |
| 20 | [Valid Parentheses](stacks-queues/0020-valid-parentheses) | 🟢&nbsp;Easy | Stack of open brackets | O(n) | O(n) |
| 155 | [Min Stack](stacks-queues/0155-min-stack) | 🟡&nbsp;Medium | Second stack of minimums | O(1) | O(n) |

### Binary search

| # | Problem | Difficulty | Pattern | Time | Space |
| --: | :-- | :-- | :-- | :-: | :-: |
| 704 | [Binary Search](binary-search/0704-binary-search) | 🟢&nbsp;Easy | Halve the search range | O(log n) | O(1) |

### Linked list

| # | Problem | Difficulty | Pattern | Time | Space |
| --: | :-- | :-- | :-- | :-: | :-: |
| 19 | [Remove Nth Node From End of List](linked-list/0019-remove-nth-node-from-end-of-list) | 🟡&nbsp;Medium | Count, then unlink | O(n) | O(1) |
| 21 | [Merge Two Sorted Lists](linked-list/0021-merge-two-sorted-lists) | 🟢&nbsp;Easy | Take the smaller head, recurse | O(m + n) | O(m + n) |
| 141 | [Linked List Cycle](linked-list/0141-linked-list-cycle) | 🟢&nbsp;Easy | Slow and fast pointers (Floyd) | O(n) | O(1) |
| 143 | [Reorder List](linked-list/0143-reorder-list) | 🟡&nbsp;Medium | Middle, reverse, weave | O(n) | O(1) |
| 206 | [Reverse Linked List](linked-list/0206-reverse-linked-list) | 🟢&nbsp;Easy | prev / curr pointer flip | O(n) | O(1) |

### Trees

| # | Problem | Difficulty | Pattern | Time | Space |
| --: | :-- | :-- | :-- | :-: | :-: |
| 98 | [Validate Binary Search Tree](trees/0098-validate-binary-search-tree) | 🟡&nbsp;Medium | Pass down (low, high) bounds | O(n) | O(h) |
| 100 | [Same Tree](trees/0100-same-tree) | 🟢&nbsp;Easy | Compare node pairs recursively | O(n) | O(h) |
| 104 | [Maximum Depth of Binary Tree](trees/0104-maximum-depth-of-binary-tree) | 🟢&nbsp;Easy | 1 + max(left, right) | O(n) | O(h) |
| 105 | [Construct Binary Tree from Preorder and Inorder Traversal](trees/0105-construct-binary-tree-from-preorder-and-inorder-traversal) | 🟡&nbsp;Medium | Root from preorder, split by inorder | O(n) | O(n) |
| 230 | [Kth Smallest Element in a BST](trees/0230-kth-smallest-element-in-a-bst) | 🟡&nbsp;Medium | Inorder walk = sorted order | O(n) | O(n) |

### Graphs

| # | Problem | Difficulty | Pattern | Time | Space |
| --: | :-- | :-- | :-- | :-: | :-: |
| 200 | [Number of Islands](graphs/0200-number-of-islands) | 🟡&nbsp;Medium | Flood fill each new island | O(m × n) | O(m × n) |
| 787 | [Cheapest Flights Within K Stops](graphs/0787-cheapest-flights-within-k-stops) | 🟡&nbsp;Medium | Bellman-Ford, k + 1 rounds | O(k · E) | O(n) |

### Dynamic programming

| # | Problem | Difficulty | Pattern | Time | Space |
| --: | :-- | :-- | :-- | :-: | :-: |
| 53 | [Maximum Subarray](dp/0053-maximum-subarray) | 🟡&nbsp;Medium | Kadane: drop a negative prefix | O(n) | O(1) |
| 62 | [Unique Paths](dp/0062-unique-paths) | 🟡&nbsp;Medium | Grid DP: up + left | O(m · n) | O(m · n) |
| 70 | [Climbing Stairs](dp/0070-climbing-stairs) | 🟢&nbsp;Easy | Fibonacci-style DP | O(n) | O(n) |
| 139 | [Word Break](dp/0139-word-break) | 🟡&nbsp;Medium | Prefix DP with memo | O(n · m · L) | O(n) |
| 198 | [House Robber](dp/0198-house-robber) | 🟡&nbsp;Medium | Take / skip DP | O(n) | O(n) |
| 300 | [Longest Increasing Subsequence](dp/0300-longest-increasing-subsequence) | 🟡&nbsp;Medium | LIS starting at i, from the right | O(n²) | O(n) |
| 322 | [Coin Change](dp/0322-coin-change) | 🟡&nbsp;Medium | Min over the last coin | O(amount · coins) | O(amount) |
| 1143 | [Longest Common Subsequence](dp/1143-longest-common-subsequence) | 🟡&nbsp;Medium | Match: diagonal + 1, else max(up, left) | O(m · n) | O(m · n) |

### Greedy, intervals & math

| # | Problem | Difficulty | Pattern | Time | Space |
| --: | :-- | :-- | :-- | :-: | :-: |
| 56 | [Merge Intervals](greedy/0056-merge-intervals) | 🟡&nbsp;Medium | Sort by start, extend or append | O(n log n) | O(n) |
| 66 | [Plus One](greedy/0066-plus-one) | 🟢&nbsp;Easy | Carry from the right | O(n) | O(1) |
| 73 | [Set Matrix Zeroes](greedy/0073-set-matrix-zeroes) | 🟡&nbsp;Medium | Record first, zero second | O(m · n) | O(m + n) |

<!-- index:end -->

## Adding a new problem

```bash
./new_problem.sh <number> <slug> <topic> <difficulty>     # or .
ew_problem.ps1 on Windows
# example:
./new_problem.sh 1 two-sum arrays Easy
```

This scaffolds the folder, `solution.py`, and a `README.md` from the template. Fill in the README, including the `Time`, `Space` and `Pattern` lines in its hidden header, then run:

```bash
python viz/build.py
```

That draws the problem's banner (light and dark versions) and rebuilds the index above. To add a step-by-step walkthrough picture, add an entry for the problem in `viz/figs_*.py` (see the existing ones) and run the build again.

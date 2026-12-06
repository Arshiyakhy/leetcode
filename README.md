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

| # | Problem | Difficulty | Topic | Solution |
|---|---------|-----------|-------|----------|
| 1 | Two Sum | Easy | arrays | [link](arrays/0001-two-sum) |
| 3 | Longest Substring Without Repeating Characters | Medium | sliding-window | [link](sliding-window/0003-longest-substring-without-repeating-characters) |
| 11 | Container With Most Water | Medium | two-pointers | [link](two-pointers/0011-container-with-most-water) |
| 15 | 3Sum | Medium | two-pointers | [link](two-pointers/0015-3sum) |
| 19 | Remove Nth Node From End of List | Medium | linked-list | [link](linked-list/0019-remove-nth-node-from-end-of-list) |
| 20 | Valid Parentheses | Easy | stacks-queues | [link](stacks-queues/0020-valid-parentheses) |
| 21 | Merge Two Sorted Lists | Easy | linked-list | [link](linked-list/0021-merge-two-sorted-lists) |
| 36 | Valid Sudoku | Medium | arrays | [link](arrays/0036-valid-sudoku) |
| 49 | Group Anagrams | Medium | arrays | [link](arrays/0049-group-anagrams) |
| 53 | Maximum Subarray | Medium | dp | [link](dp/0053-maximum-subarray) |
| 56 | Merge Intervals | Medium | greedy | [link](greedy/0056-merge-intervals) |
| 62 | Unique Paths | Medium | dp | [link](dp/0062-unique-paths) |
| 66 | Plus One | Easy | greedy | [link](greedy/0066-plus-one) |
| 70 | Climbing Stairs | Easy | dp | [link](dp/0070-climbing-stairs) |
| 73 | Set Matrix Zeroes | Medium | greedy | [link](greedy/0073-set-matrix-zeroes) |
| 98 | Validate Binary Search Tree | Medium | trees | [link](trees/0098-validate-binary-search-tree) |
| 100 | Same Tree | Easy | trees | [link](trees/0100-same-tree) |
| 104 | Maximum Depth of Binary Tree | Easy | trees | [link](trees/0104-maximum-depth-of-binary-tree) |
| 105 | Construct Binary Tree from Preorder and Inorder Traversal | Medium | trees | [link](trees/0105-construct-binary-tree-from-preorder-and-inorder-traversal) |
| 121 | Best Time to Buy and Sell Stock | Easy | sliding-window | [link](sliding-window/0121-best-time-to-buy-and-sell-stock) |
| 125 | Valid Palindrome | Easy | two-pointers | [link](two-pointers/0125-valid-palindrome) |
| 128 | Longest Consecutive Sequence | Medium | arrays | [link](arrays/0128-longest-consecutive-sequence) |
| 139 | Word Break | Medium | dp | [link](dp/0139-word-break) |
| 141 | Linked List Cycle | Easy | linked-list | [link](linked-list/0141-linked-list-cycle) |
| 143 | Reorder List | Medium | linked-list | [link](linked-list/0143-reorder-list) |
| 155 | Min Stack | Medium | stacks-queues | [link](stacks-queues/0155-min-stack) |
| 167 | Two Sum II - Input Array Is Sorted | Medium | two-pointers | [link](two-pointers/0167-two-sum-ii-input-array-is-sorted) |
| 198 | House Robber | Medium | dp | [link](dp/0198-house-robber) |
| 200 | Number of Islands | Medium | graphs | [link](graphs/0200-number-of-islands) |
| 206 | Reverse Linked List | Easy | linked-list | [link](linked-list/0206-reverse-linked-list) |
| 217 | Contains Duplicate | Easy | arrays | [link](arrays/0217-contains-duplicate) |
| 230 | Kth Smallest Element in a BST | Medium | trees | [link](trees/0230-kth-smallest-element-in-a-bst) |
| 238 | Product of Array Except Self | Medium | arrays | [link](arrays/0238-product-of-array-except-self) |
| 242 | Valid Anagram | Easy | arrays | [link](arrays/0242-valid-anagram) |
| 300 | Longest Increasing Subsequence | Medium | dp | [link](dp/0300-longest-increasing-subsequence) |
| 322 | Coin Change | Medium | dp | [link](dp/0322-coin-change) |
| 347 | Top K Frequent Elements | Medium | arrays | [link](arrays/0347-top-k-frequent-elements) |
| 704 | Binary Search | Easy | binary-search | [link](binary-search/0704-binary-search) |
| 787 | Cheapest Flights Within K Stops | Medium | graphs | [link](graphs/0787-cheapest-flights-within-k-stops) |

## Adding a new problem

```bash
./new_problem.sh <number> <slug> <topic> <difficulty>
# example:
./new_problem.sh 1 two-sum arrays Easy
```

This scaffolds the folder, `solution.py`, and a `README.md` from the template, and prints the index row to paste above.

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

> **Study it interactively:** the [review notebook](https://arshiyakhy.github.io/leetcode/) has a progress dashboard, search and filters, a live Python runner and spaced-repetition flashcards. Build it locally with `python review/build.py`.

## Part 1 · NeetCode 150

**47 / 150** solved · **36 / 75** of the Blind 75 (marked ⭐)

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/neetcode-dark.svg">
  <img alt="NeetCode 150 progress map, one tile per problem" src="assets/neetcode-light.svg" width="100%">
</picture>

### Arrays & hashing

| # | Problem | Difficulty | Pattern | Time | Space |
| --: | :-- | :-- | :-- | :-: | :-: |
| 1 | [Two Sum](arrays/0001-two-sum) ⭐ | 🟢&nbsp;Easy | Seen-it-before hash map | O(n) | O(n) |
| 36 | [Valid Sudoku](arrays/0036-valid-sudoku) | 🟡&nbsp;Medium | One set per row, column and box | O(1) | O(1) |
| 49 | [Group Anagrams](arrays/0049-group-anagrams) ⭐ | 🟡&nbsp;Medium | Letter-count signature as key | O(n · m) | O(n · m) |
| 128 | [Longest Consecutive Sequence](arrays/0128-longest-consecutive-sequence) ⭐ | 🟡&nbsp;Medium | Only count from sequence starts | O(n) | O(n) |
| 217 | [Contains Duplicate](arrays/0217-contains-duplicate) ⭐ | 🟢&nbsp;Easy | Seen-it-before hash set | O(n) | O(n) |
| 238 | [Product of Array Except Self](arrays/0238-product-of-array-except-self) ⭐ | 🟡&nbsp;Medium | Prefix × suffix products | O(n) | O(1) extra |
| 242 | [Valid Anagram](arrays/0242-valid-anagram) ⭐ | 🟢&nbsp;Easy | Count up, count down | O(n) | O(1) |
| 347 | [Top K Frequent Elements](arrays/0347-top-k-frequent-elements) ⭐ | 🟡&nbsp;Medium | Bucket sort by frequency | O(n) | O(n) |

### Two pointers

| # | Problem | Difficulty | Pattern | Time | Space |
| --: | :-- | :-- | :-- | :-: | :-: |
| 11 | [Container With Most Water](two-pointers/0011-container-with-most-water) ⭐ | 🟡&nbsp;Medium | Move the shorter wall inward | O(n) | O(1) |
| 15 | [3Sum](two-pointers/0015-3sum) ⭐ | 🟡&nbsp;Medium | Sort, fix one, two pointers | O(n²) | O(1) extra |
| 125 | [Valid Palindrome](two-pointers/0125-valid-palindrome) ⭐ | 🟢&nbsp;Easy | Clean, then compare ends | O(n) | O(n) |
| 167 | [Two Sum II - Input Array Is Sorted](two-pointers/0167-two-sum-ii-input-array-is-sorted) | 🟡&nbsp;Medium | Squeeze from both ends | O(n) | O(1) |

### Sliding window

| # | Problem | Difficulty | Pattern | Time | Space |
| --: | :-- | :-- | :-- | :-: | :-: |
| 3 | [Longest Substring Without Repeating Characters](sliding-window/0003-longest-substring-without-repeating-characters) ⭐ | 🟡&nbsp;Medium | Grow right, shrink left on repeat | O(n) | O(min(n, Σ)) |
| 121 | [Best Time to Buy and Sell Stock](sliding-window/0121-best-time-to-buy-and-sell-stock) ⭐ | 🟢&nbsp;Easy | Track the lowest price so far | O(n) | O(1) |

### Stack

| # | Problem | Difficulty | Pattern | Time | Space |
| --: | :-- | :-- | :-- | :-: | :-: |
| 20 | [Valid Parentheses](stacks-queues/0020-valid-parentheses) ⭐ | 🟢&nbsp;Easy | Stack of open brackets | O(n) | O(n) |
| 155 | [Min Stack](stacks-queues/0155-min-stack) | 🟡&nbsp;Medium | Second stack of minimums | O(1) | O(n) |

### Binary search

| # | Problem | Difficulty | Pattern | Time | Space |
| --: | :-- | :-- | :-- | :-: | :-: |
| 704 | [Binary Search](binary-search/0704-binary-search) | 🟢&nbsp;Easy | Halve the search range | O(log n) | O(1) |

### Linked list

| # | Problem | Difficulty | Pattern | Time | Space |
| --: | :-- | :-- | :-- | :-: | :-: |
| 19 | [Remove Nth Node From End of List](linked-list/0019-remove-nth-node-from-end-of-list) ⭐ | 🟡&nbsp;Medium | Count, then unlink | O(n) | O(1) |
| 21 | [Merge Two Sorted Lists](linked-list/0021-merge-two-sorted-lists) ⭐ | 🟢&nbsp;Easy | Take the smaller head, recurse | O(m + n) | O(m + n) |
| 25 | [Reverse Nodes in k-Group](linked-list/0025-reverse-nodes-in-k-group) | 🔴&nbsp;Hard | Reverse a block, recurse on the rest | O(n) | O(n / k) |
| 141 | [Linked List Cycle](linked-list/0141-linked-list-cycle) ⭐ | 🟢&nbsp;Easy | Slow and fast pointers (Floyd) | O(n) | O(1) |
| 143 | [Reorder List](linked-list/0143-reorder-list) ⭐ | 🟡&nbsp;Medium | Middle, reverse, weave | O(n) | O(1) |
| 206 | [Reverse Linked List](linked-list/0206-reverse-linked-list) ⭐ | 🟢&nbsp;Easy | prev / curr pointer flip | O(n) | O(1) |
| 287 | [Find the Duplicate Number](linked-list/0287-find-the-duplicate-number) | 🟡&nbsp;Medium | Floyd's cycle detection on indices | O(n) | O(1) |

### Trees

| # | Problem | Difficulty | Pattern | Time | Space |
| --: | :-- | :-- | :-- | :-: | :-: |
| 98 | [Validate Binary Search Tree](trees/0098-validate-binary-search-tree) ⭐ | 🟡&nbsp;Medium | Pass down (low, high) bounds | O(n) | O(h) |
| 100 | [Same Tree](trees/0100-same-tree) ⭐ | 🟢&nbsp;Easy | Compare node pairs recursively | O(n) | O(h) |
| 104 | [Maximum Depth of Binary Tree](trees/0104-maximum-depth-of-binary-tree) ⭐ | 🟢&nbsp;Easy | 1 + max(left, right) | O(n) | O(h) |
| 105 | [Construct Binary Tree from Preorder and Inorder Traversal](trees/0105-construct-binary-tree-from-preorder-and-inorder-traversal) ⭐ | 🟡&nbsp;Medium | Root from preorder, split by inorder | O(n) | O(n) |
| 226 | [Invert Binary Tree](trees/0226-invert-binary-tree) ⭐ | 🟢&nbsp;Easy | Swap children, recurse | O(n) | O(h) |
| 230 | [Kth Smallest Element in a BST](trees/0230-kth-smallest-element-in-a-bst) ⭐ | 🟡&nbsp;Medium | Inorder walk = sorted order | O(n) | O(n) |

### Graphs

| # | Problem | Difficulty | Pattern | Time | Space |
| --: | :-- | :-- | :-- | :-: | :-: |
| 200 | [Number of Islands](graphs/0200-number-of-islands) ⭐ | 🟡&nbsp;Medium | Flood fill each new island | O(m × n) | O(m × n) |
| 787 | [Cheapest Flights Within K Stops](graphs/0787-cheapest-flights-within-k-stops) | 🟡&nbsp;Medium | Bellman-Ford, k + 1 rounds | O(k · E) | O(n) |

### Dynamic programming

| # | Problem | Difficulty | Pattern | Time | Space |
| --: | :-- | :-- | :-- | :-: | :-: |
| 53 | [Maximum Subarray](dp/0053-maximum-subarray) ⭐ | 🟡&nbsp;Medium | Kadane: drop a negative prefix | O(n) | O(1) |
| 62 | [Unique Paths](dp/0062-unique-paths) ⭐ | 🟡&nbsp;Medium | Grid DP: up + left | O(m · n) | O(m · n) |
| 70 | [Climbing Stairs](dp/0070-climbing-stairs) ⭐ | 🟢&nbsp;Easy | Fibonacci-style DP | O(n) | O(n) |
| 72 | [Edit Distance](dp/0072-edit-distance) | 🟡&nbsp;Medium | Match: diagonal, else 1 + min(up, left, diagonal) | O(m · n) | O(m · n) |
| 139 | [Word Break](dp/0139-word-break) ⭐ | 🟡&nbsp;Medium | Prefix DP with memo | O(n · m · L) | O(n) |
| 198 | [House Robber](dp/0198-house-robber) ⭐ | 🟡&nbsp;Medium | Take / skip DP | O(n) | O(n) |
| 300 | [Longest Increasing Subsequence](dp/0300-longest-increasing-subsequence) ⭐ | 🟡&nbsp;Medium | LIS starting at i, from the right | O(n²) | O(n) |
| 322 | [Coin Change](dp/0322-coin-change) ⭐ | 🟡&nbsp;Medium | Min over the last coin | O(amount · coins) | O(amount) |
| 518 | [Coin Change II](dp/0518-coin-change-ii) | 🟡&nbsp;Medium | Unbounded knapsack: up + left by coin | O(n · amount) | O(n · amount) |
| 1143 | [Longest Common Subsequence](dp/1143-longest-common-subsequence) ⭐ | 🟡&nbsp;Medium | Match: diagonal + 1, else max(up, left) | O(m · n) | O(m · n) |

### Greedy, intervals & math

| # | Problem | Difficulty | Pattern | Time | Space |
| --: | :-- | :-- | :-- | :-: | :-: |
| 48 | [Rotate Image](greedy/0048-rotate-image) ⭐ | 🟡&nbsp;Medium | Copy, then place rotated | O(n²) | O(n²) |
| 50 | [Pow(x, n)](greedy/0050-powx-n) | 🟡&nbsp;Medium | Fast exponentiation by squaring | O(log n) | O(log n) |
| 56 | [Merge Intervals](greedy/0056-merge-intervals) ⭐ | 🟡&nbsp;Medium | Sort by start, extend or append | O(n log n) | O(n) |
| 66 | [Plus One](greedy/0066-plus-one) | 🟢&nbsp;Easy | Carry from the right | O(n) | O(1) |
| 73 | [Set Matrix Zeroes](greedy/0073-set-matrix-zeroes) ⭐ | 🟡&nbsp;Medium | Record first, zero second | O(m · n) | O(m + n) |

## Part 2 · Beyond the 150

**41** more problems solved outside the NeetCode 150.

### Arrays & hashing

| # | Problem | Difficulty | Pattern | Time | Space |
| --: | :-- | :-- | :-- | :-: | :-: |
| 13 | [Roman to Integer](arrays/0013-roman-to-integer) | 🟢&nbsp;Easy | Subtract when a smaller symbol comes first | O(n) | O(1) |
| 14 | [Longest Common Prefix](arrays/0014-longest-common-prefix) | 🟢&nbsp;Easy | Sort, compare first and last | O(n log n · m) | O(1) extra |
| 58 | [Length of Last Word](arrays/0058-length-of-last-word) | 🟢&nbsp;Easy | Strip, split, take the last | O(n) | O(n) |
| 396 | [Rotate Function](arrays/0396-rotate-function) | 🟡&nbsp;Medium | Derive F(k) from F(k − 1) | O(n) | O(1) |
| 448 | [Find All Numbers Disappeared in an Array](arrays/0448-find-all-numbers-disappeared-in-an-array) | 🟢&nbsp;Easy | Set of seen values, check 1..n | O(n) | O(n) |
| 1169 | [Invalid Transactions](arrays/1169-invalid-transactions) | 🟡&nbsp;Medium | Parse once, compare every pair | O(n²) | O(n) |
| 1502 | [Can Make Arithmetic Progression From Sequence](arrays/1502-can-make-arithmetic-progression-from-sequence) | 🟢&nbsp;Easy | Sort, then check equal gaps | O(n log n) | O(1) |
| 1604 | [Alert Using Same Key-Card Three or More Times in a One Hour Period](arrays/1604-alert-using-same-key-card-three-or-more-times-in-a-one-hour-period) | 🟡&nbsp;Medium | Group by person, sort, window of 3 | O(n log n) | O(n) |
| 1732 | [Find the Highest Altitude](arrays/1732-find-the-highest-altitude) | 🟢&nbsp;Easy | Running sum, track the max | O(n) | O(1) |
| 1929 | [Concatenation of Array](arrays/1929-concatenation-of-array) | 🟢&nbsp;Easy | Build the output by repeating the input | O(n) | O(n) |
| 2043 | [Simple Bank System](arrays/2043-simple-bank-system) | 🟡&nbsp;Medium | Validate, then mutate | O(1) per operation | O(n) |
| 2483 | [Minimum Penalty for a Shop](arrays/2483-minimum-penalty-for-a-shop) | 🟡&nbsp;Medium | Running penalty as the closing hour moves | O(n) | O(1) |
| 2553 | [Separate the Digits in an Array](arrays/2553-separate-the-digits-in-an-array) | 🟢&nbsp;Easy | Flatten digits with a nested comprehension | O(D) | O(D) |

### Two pointers

| # | Problem | Difficulty | Pattern | Time | Space |
| --: | :-- | :-- | :-- | :-: | :-: |
| 26 | [Remove Duplicates from Sorted Array](two-pointers/0026-remove-duplicates-from-sorted-array) | 🟢&nbsp;Easy | Write when the value changes | O(n) | O(1) |
| 27 | [Remove Element](two-pointers/0027-remove-element) | 🟢&nbsp;Easy | Write pointer keeps the survivors | O(n) | O(1) |
| 28 | [Find the Index of the First Occurrence in a String](two-pointers/0028-find-the-index-of-the-first-occurrence-in-a-string) | 🟢&nbsp;Easy | Slide a window the size of the needle | O((n − m) · m) | O(m) |
| 31 | [Next Permutation](two-pointers/0031-next-permutation) | 🟡&nbsp;Medium | Pivot, swap, reverse the suffix | O(n) | O(1) |
| 283 | [Move Zeroes](two-pointers/0283-move-zeroes) | 🟢&nbsp;Easy | Slow writer, fast reader | O(n) | O(1) |

### Binary search

| # | Problem | Difficulty | Pattern | Time | Space |
| --: | :-- | :-- | :-- | :-: | :-: |
| 69 | [Sqrt(x)](binary-search/0069-sqrtx) | 🟢&nbsp;Easy | Integer square root | O(1) | O(1) |

### Linked list

| # | Problem | Difficulty | Pattern | Time | Space |
| --: | :-- | :-- | :-- | :-: | :-: |
| 83 | [Remove Duplicates from Sorted List](linked-list/0083-remove-duplicates-from-sorted-list) | 🟢&nbsp;Easy | Skip equal neighbours in place | O(n) | O(1) |
| 92 | [Reverse Linked List II](linked-list/0092-reverse-linked-list-ii) | 🟡&nbsp;Medium | Cut out the range, reverse, reconnect | O(n) | O(1) |
| 142 | [Linked List Cycle II](linked-list/0142-linked-list-cycle-ii) | 🟡&nbsp;Medium | Floyd: meet, then reset one pointer | O(n) | O(1) |
| 203 | [Remove Linked List Elements](linked-list/0203-remove-linked-list-elements) | 🟢&nbsp;Easy | Dummy head + prev pointer | O(n) | O(1) |
| 234 | [Palindrome Linked List](linked-list/0234-palindrome-linked-list) | 🟢&nbsp;Easy | Middle, reverse the second half, compare | O(n) | O(1) |
| 237 | [Delete Node in a Linked List](linked-list/0237-delete-node-in-a-linked-list) | 🟡&nbsp;Medium | Copy the next node, then skip it | O(1) | O(1) |
| 328 | [Odd Even Linked List](linked-list/0328-odd-even-linked-list) | 🟡&nbsp;Medium | Two dummy lists, then join | O(n) | O(1) |
| 876 | [Middle of the Linked List](linked-list/0876-middle-of-the-linked-list) | 🟢&nbsp;Easy | Slow / fast pointers | O(n) | O(1) |
| 2095 | [Delete the Middle Node of a Linked List](linked-list/2095-delete-the-middle-node-of-a-linked-list) | 🟡&nbsp;Medium | Slow / fast to find the middle | O(n) | O(1) |

### Trees

| # | Problem | Difficulty | Pattern | Time | Space |
| --: | :-- | :-- | :-- | :-: | :-: |
| 94 | [Binary Tree Inorder Traversal](trees/0094-binary-tree-inorder-traversal) | 🟢&nbsp;Easy | Left, node, right | O(n) | O(n) |
| 101 | [Symmetric Tree](trees/0101-symmetric-tree) | 🟢&nbsp;Easy | Mirror-compare two subtrees | O(n) | O(h) |
| 450 | [Delete Node in a BST](trees/0450-delete-node-in-a-bst) | 🟡&nbsp;Medium | Replace with the in-order successor | O(h) | O(h) |
| 700 | [Search in a Binary Search Tree](trees/0700-search-in-a-binary-search-tree) | 🟢&nbsp;Easy | Go left or right by comparing | O(h) | O(h) |

### Dynamic programming

| # | Problem | Difficulty | Pattern | Time | Space |
| --: | :-- | :-- | :-- | :-: | :-: |
| 64 | [Minimum Path Sum](dp/0064-minimum-path-sum) | 🟡&nbsp;Medium | Grid DP: min(up, left) + cell | O(m · n) | O(m · n) |

### Greedy, intervals & math

| # | Problem | Difficulty | Pattern | Time | Space |
| --: | :-- | :-- | :-- | :-: | :-: |
| 9 | [Palindrome Number](greedy/0009-palindrome-number) | 🟢&nbsp;Easy | Compare with the reverse | O(log x) | O(log x) |
| 231 | [Power of Two](greedy/0231-power-of-two) | 🟢&nbsp;Easy | Divide by 2 until you can't | O(log n) | O(1) |
| 263 | [Ugly Number](greedy/0263-ugly-number) | 🟢&nbsp;Easy | Strip factors 2, 3 and 5 | O(log n) | O(1) |
| 326 | [Power of Three](greedy/0326-power-of-three) | 🟢&nbsp;Easy | Divide by 3 until you can't | O(log n) | O(1) |
| 342 | [Power of Four](greedy/0342-power-of-four) | 🟢&nbsp;Easy | Divide by 4 until you can't | O(log n) | O(1) |
| 412 | [Fizz Buzz](greedy/0412-fizz-buzz) | 🟢&nbsp;Easy | Check the most specific case first | O(n) | O(1) extra |
| 2303 | [Calculate Amount Paid in Taxes](greedy/2303-calculate-amount-paid-in-taxes) | 🟢&nbsp;Easy | Walk the brackets, tax each slice | O(b) | O(1) |
| 2485 | [Find the Pivot Integer](greedy/2485-find-the-pivot-integer) | 🟢&nbsp;Easy | Total minus prefix gives the suffix | O(n) | O(1) |

<!-- index:end -->

## Adding a new problem

```bash
./new_problem.sh <number> <slug> <topic> <difficulty>     # or .\new_problem.ps1 on Windows
# example:
./new_problem.sh 1 two-sum arrays Easy
```

This scaffolds the folder, `solution.py`, and a `README.md` from the template. (For a problem solved in C, save the code as `solution.c` instead. If you also solved it in another language, add `solution.c` or `solution.cpp` next to `solution.py` and an "Also in C" or "Also in C++" section to the README.) Fill in the README, including the `Time`, `Space` and `Pattern` lines in its hidden header, then run:

```bash
python viz/build.py      # banners, walkthrough figures, this index and the NeetCode 150 map
python review/build.py   # optional: the interactive notebook, as review/index.html
```

Whether a problem goes in Part 1 or Part 2 is automatic: `viz/lists.py` holds the NeetCode 150 and Blind 75 lists. To add a step-by-step walkthrough picture, add an entry for the problem in `viz/figs_*.py` (see the existing ones) and run the build again.

## The interactive notebook

`review/index.html` is one self-contained page built from every problem folder:

- **Dashboard:** NeetCode 150 and Blind 75 progress, and a map of all 150 problems. Solved tiles open your notes; unsolved ones open LeetCode.
- **Problem pages:** notes, figures and code, plus **Run it**, which runs the Python solution in the browser (Pyodide) so you can change the code or tests and see the output.
- **Review deck:** flashcards with spaced repetition. See the problem, recall the idea, reveal it, then rate yourself Again / Hard / Good / Easy; that schedules the next review. Ratings are saved in your browser.
- **Practice mode:** hides the answer, and the runner starts with an empty `Solution` so you can solve it again.

Pushing to `main` publishes it with GitHub Pages (`.github/workflows/pages.yml`) once Pages is set to deploy from GitHub Actions in the repo settings.

## Daily drill

Five times a day (9 AM, 12 PM, 3 PM, 6 PM and 9 PM US Eastern), `.github/workflows/drill.yml` sends a push notification to the ntfy app on my phone with one problem: four of the five from the NeetCode 150, one from beyond it. The order is shuffled, so nothing repeats until everything has come up.

Tapping it opens a **lesson** on that problem (`#drill/<problem>` on the notebook site), built like a language-learning app: read the problem → three quick multiple-choice checks (the pattern, the time, the space) with instant right/wrong feedback → the key idea → the walkthrough → every solution in tabs → "I knew it" or "Still shaky". Lessons earn XP and crowns, keep a daily streak, and count toward a goal of 5 a day. The notebook's home page is a learning path with one unit per NeetCode category. **Random lesson** picks a problem you haven't seen in a while, and shaky ones come back about three times as often. Progress is saved in the browser. The ntfy topic is stored in the repo secret `NTFY_TOPIC`; run the workflow by hand from the Actions tab to get one right away.

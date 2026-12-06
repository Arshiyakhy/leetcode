"""Problem lists: NeetCode 150 (by its own categories) and Blind 75.

NEETCODE_150 is (category, [(number, slug, title, difficulty), ...]).
A problem in the repo counts toward a list when its folder slug is in it.
"""

_RAW = """
Arrays & Hashing
217 contains-duplicate|Contains Duplicate|E
242 valid-anagram|Valid Anagram|E
1 two-sum|Two Sum|E
49 group-anagrams|Group Anagrams|M
347 top-k-frequent-elements|Top K Frequent Elements|M
271 encode-and-decode-strings|Encode and Decode Strings|M
238 product-of-array-except-self|Product of Array Except Self|M
36 valid-sudoku|Valid Sudoku|M
128 longest-consecutive-sequence|Longest Consecutive Sequence|M
Two Pointers
125 valid-palindrome|Valid Palindrome|E
167 two-sum-ii-input-array-is-sorted|Two Sum II - Input Array Is Sorted|M
15 3sum|3Sum|M
11 container-with-most-water|Container With Most Water|M
42 trapping-rain-water|Trapping Rain Water|H
Sliding Window
121 best-time-to-buy-and-sell-stock|Best Time to Buy and Sell Stock|E
3 longest-substring-without-repeating-characters|Longest Substring Without Repeating Characters|M
424 longest-repeating-character-replacement|Longest Repeating Character Replacement|M
567 permutation-in-string|Permutation in String|M
76 minimum-window-substring|Minimum Window Substring|H
239 sliding-window-maximum|Sliding Window Maximum|H
Stack
20 valid-parentheses|Valid Parentheses|E
155 min-stack|Min Stack|M
150 evaluate-reverse-polish-notation|Evaluate Reverse Polish Notation|M
22 generate-parentheses|Generate Parentheses|M
739 daily-temperatures|Daily Temperatures|M
853 car-fleet|Car Fleet|M
84 largest-rectangle-in-histogram|Largest Rectangle in Histogram|H
Binary Search
704 binary-search|Binary Search|E
74 search-a-2d-matrix|Search a 2D Matrix|M
875 koko-eating-bananas|Koko Eating Bananas|M
153 find-minimum-in-rotated-sorted-array|Find Minimum in Rotated Sorted Array|M
33 search-in-rotated-sorted-array|Search in Rotated Sorted Array|M
981 time-based-key-value-store|Time Based Key-Value Store|M
4 median-of-two-sorted-arrays|Median of Two Sorted Arrays|H
Linked List
206 reverse-linked-list|Reverse Linked List|E
21 merge-two-sorted-lists|Merge Two Sorted Lists|E
141 linked-list-cycle|Linked List Cycle|E
143 reorder-list|Reorder List|M
19 remove-nth-node-from-end-of-list|Remove Nth Node From End of List|M
138 copy-list-with-random-pointer|Copy List with Random Pointer|M
2 add-two-numbers|Add Two Numbers|M
287 find-the-duplicate-number|Find the Duplicate Number|M
146 lru-cache|LRU Cache|M
23 merge-k-sorted-lists|Merge k Sorted Lists|H
25 reverse-nodes-in-k-group|Reverse Nodes in k-Group|H
Trees
226 invert-binary-tree|Invert Binary Tree|E
104 maximum-depth-of-binary-tree|Maximum Depth of Binary Tree|E
543 diameter-of-binary-tree|Diameter of Binary Tree|E
110 balanced-binary-tree|Balanced Binary Tree|E
100 same-tree|Same Tree|E
572 subtree-of-another-tree|Subtree of Another Tree|E
235 lowest-common-ancestor-of-a-binary-search-tree|Lowest Common Ancestor of a Binary Search Tree|M
102 binary-tree-level-order-traversal|Binary Tree Level Order Traversal|M
199 binary-tree-right-side-view|Binary Tree Right Side View|M
1448 count-good-nodes-in-binary-tree|Count Good Nodes in Binary Tree|M
98 validate-binary-search-tree|Validate Binary Search Tree|M
230 kth-smallest-element-in-a-bst|Kth Smallest Element in a BST|M
105 construct-binary-tree-from-preorder-and-inorder-traversal|Construct Binary Tree from Preorder and Inorder Traversal|M
124 binary-tree-maximum-path-sum|Binary Tree Maximum Path Sum|H
297 serialize-and-deserialize-binary-tree|Serialize and Deserialize Binary Tree|H
Tries
208 implement-trie-prefix-tree|Implement Trie (Prefix Tree)|M
211 design-add-and-search-words-data-structure|Design Add and Search Words Data Structure|M
212 word-search-ii|Word Search II|H
Heap / Priority Queue
703 kth-largest-element-in-a-stream|Kth Largest Element in a Stream|E
1046 last-stone-weight|Last Stone Weight|E
973 k-closest-points-to-origin|K Closest Points to Origin|M
215 kth-largest-element-in-an-array|Kth Largest Element in an Array|M
621 task-scheduler|Task Scheduler|M
355 design-twitter|Design Twitter|M
295 find-median-from-data-stream|Find Median from Data Stream|H
Backtracking
78 subsets|Subsets|M
39 combination-sum|Combination Sum|M
46 permutations|Permutations|M
90 subsets-ii|Subsets II|M
40 combination-sum-ii|Combination Sum II|M
79 word-search|Word Search|M
131 palindrome-partitioning|Palindrome Partitioning|M
17 letter-combinations-of-a-phone-number|Letter Combinations of a Phone Number|M
51 n-queens|N-Queens|H
Graphs
200 number-of-islands|Number of Islands|M
695 max-area-of-island|Max Area of Island|M
133 clone-graph|Clone Graph|M
286 walls-and-gates|Walls and Gates|M
994 rotting-oranges|Rotting Oranges|M
417 pacific-atlantic-water-flow|Pacific Atlantic Water Flow|M
130 surrounded-regions|Surrounded Regions|M
207 course-schedule|Course Schedule|M
210 course-schedule-ii|Course Schedule II|M
261 graph-valid-tree|Graph Valid Tree|M
323 number-of-connected-components-in-an-undirected-graph|Number of Connected Components in an Undirected Graph|M
684 redundant-connection|Redundant Connection|M
127 word-ladder|Word Ladder|H
Advanced Graphs
332 reconstruct-itinerary|Reconstruct Itinerary|H
1584 min-cost-to-connect-all-points|Min Cost to Connect All Points|M
743 network-delay-time|Network Delay Time|M
778 swim-in-rising-water|Swim in Rising Water|H
269 alien-dictionary|Alien Dictionary|H
787 cheapest-flights-within-k-stops|Cheapest Flights Within K Stops|M
1-D Dynamic Programming
70 climbing-stairs|Climbing Stairs|E
746 min-cost-climbing-stairs|Min Cost Climbing Stairs|E
198 house-robber|House Robber|M
213 house-robber-ii|House Robber II|M
5 longest-palindromic-substring|Longest Palindromic Substring|M
647 palindromic-substrings|Palindromic Substrings|M
91 decode-ways|Decode Ways|M
322 coin-change|Coin Change|M
152 maximum-product-subarray|Maximum Product Subarray|M
139 word-break|Word Break|M
300 longest-increasing-subsequence|Longest Increasing Subsequence|M
416 partition-equal-subset-sum|Partition Equal Subset Sum|M
2-D Dynamic Programming
62 unique-paths|Unique Paths|M
1143 longest-common-subsequence|Longest Common Subsequence|M
309 best-time-to-buy-and-sell-stock-with-cooldown|Best Time to Buy and Sell Stock with Cooldown|M
518 coin-change-ii|Coin Change II|M
494 target-sum|Target Sum|M
97 interleaving-string|Interleaving String|M
329 longest-increasing-path-in-a-matrix|Longest Increasing Path in a Matrix|H
115 distinct-subsequences|Distinct Subsequences|H
72 edit-distance|Edit Distance|M
312 burst-balloons|Burst Balloons|H
10 regular-expression-matching|Regular Expression Matching|H
Greedy
53 maximum-subarray|Maximum Subarray|M
55 jump-game|Jump Game|M
45 jump-game-ii|Jump Game II|M
134 gas-station|Gas Station|M
846 hand-of-straights|Hand of Straights|M
1899 merge-triplets-to-form-target-triplet|Merge Triplets to Form Target Triplet|M
763 partition-labels|Partition Labels|M
678 valid-parenthesis-string|Valid Parenthesis String|M
Intervals
57 insert-interval|Insert Interval|M
56 merge-intervals|Merge Intervals|M
435 non-overlapping-intervals|Non-overlapping Intervals|M
252 meeting-rooms|Meeting Rooms|E
253 meeting-rooms-ii|Meeting Rooms II|M
1851 minimum-interval-to-include-each-query|Minimum Interval to Include Each Query|H
Math & Geometry
48 rotate-image|Rotate Image|M
54 spiral-matrix|Spiral Matrix|M
73 set-matrix-zeroes|Set Matrix Zeroes|M
202 happy-number|Happy Number|E
66 plus-one|Plus One|E
50 powx-n|Pow(x, n)|M
43 multiply-strings|Multiply Strings|M
2013 detect-squares|Detect Squares|M
Bit Manipulation
136 single-number|Single Number|E
191 number-of-1-bits|Number of 1 Bits|E
338 counting-bits|Counting Bits|E
190 reverse-bits|Reverse Bits|E
268 missing-number|Missing Number|E
371 sum-of-two-integers|Sum of Two Integers|M
7 reverse-integer|Reverse Integer|M
"""

BLIND_75 = set("""
two-sum best-time-to-buy-and-sell-stock contains-duplicate product-of-array-except-self maximum-subarray
maximum-product-subarray find-minimum-in-rotated-sorted-array search-in-rotated-sorted-array 3sum
container-with-most-water sum-of-two-integers number-of-1-bits counting-bits missing-number reverse-bits
climbing-stairs coin-change longest-increasing-subsequence longest-common-subsequence word-break
combination-sum house-robber house-robber-ii decode-ways unique-paths jump-game clone-graph course-schedule
pacific-atlantic-water-flow number-of-islands longest-consecutive-sequence alien-dictionary graph-valid-tree
number-of-connected-components-in-an-undirected-graph insert-interval merge-intervals non-overlapping-intervals
meeting-rooms meeting-rooms-ii reverse-linked-list linked-list-cycle merge-two-sorted-lists merge-k-sorted-lists
remove-nth-node-from-end-of-list reorder-list set-matrix-zeroes spiral-matrix rotate-image word-search
longest-substring-without-repeating-characters longest-repeating-character-replacement minimum-window-substring
valid-anagram group-anagrams valid-parentheses valid-palindrome longest-palindromic-substring palindromic-substrings
encode-and-decode-strings maximum-depth-of-binary-tree same-tree invert-binary-tree binary-tree-maximum-path-sum
binary-tree-level-order-traversal serialize-and-deserialize-binary-tree subtree-of-another-tree
construct-binary-tree-from-preorder-and-inorder-traversal validate-binary-search-tree kth-smallest-element-in-a-bst
lowest-common-ancestor-of-a-binary-search-tree implement-trie-prefix-tree design-add-and-search-words-data-structure
word-search-ii top-k-frequent-elements find-median-from-data-stream
""".split())

DIFF = {"E": "Easy", "M": "Medium", "H": "Hard"}
NEETCODE_150: list[tuple[str, list[tuple[int, str, str, str]]]] = []
for _line in _RAW.strip().splitlines():
    if "|" in _line:
        _num, _rest = _line.split(" ", 1)
        _slug, _title, _d = _rest.split("|")
        NEETCODE_150[-1][1].append((int(_num), _slug, _title, DIFF[_d]))
    else:
        NEETCODE_150.append((_line, []))

NEETCODE_SLUGS = {p[1] for _, ps in NEETCODE_150 for p in ps}
assert len(NEETCODE_SLUGS) == 150, len(NEETCODE_SLUGS)
assert len(BLIND_75) == 75 and BLIND_75 <= NEETCODE_SLUGS, (len(BLIND_75), BLIND_75 - NEETCODE_SLUGS)


def lists_for(slug: str) -> list[str]:
    out = []
    if slug in NEETCODE_SLUGS:
        out.append("NeetCode 150")
    if slug in BLIND_75:
        out.append("Blind 75")
    return out

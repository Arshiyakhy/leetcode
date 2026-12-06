<!--
Title: Top K Frequent Elements
Difficulty: Medium
Topic: Hash Map, Bucket Sort
Link: https://leetcode.com/problems/top-k-frequent-elements/
-->

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
  <img alt="347. Top K Frequent Elements · Medium · O(n) time, O(n) space" src="assets/banner-light.svg" width="100%">
</picture>

<p align="center">
  <a href="https://leetcode.com/problems/top-k-frequent-elements/"><b>Open on LeetCode ↗</b></a> &nbsp;·&nbsp;
  <a href="solution.py"><b>solution.py</b></a> &nbsp;·&nbsp;
  <a href="../../README.md"><b>All problems</b></a>
</p>

## The problem

Given an integer array `nums` and an integer `k`, return the `k` most frequent elements (any order).

## The idea

> [!TIP]
> A count can be at most n, so make buckets 0..n indexed by frequency and read them from the top. No sorting needed.

A frequency can never be larger than `len(nums)`. That means frequencies fit in a fixed-size array of buckets indexed by count — so we can "sort by frequency" in linear time with **bucket sort** instead of a heap or a full sort.

## See it work

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/walkthrough-dark.svg">
  <img alt="Step-by-step walkthrough of 347. Top K Frequent Elements" src="assets/walkthrough-light.svg" width="100%">
</picture>

## The code

```python
class Solution(object):
    def topKFrequent(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: List[int]
        """
        count = {}
        freq = [[] for i in range(len(nums) + 1)]

        for n in nums:
            count[n] = 1 + count.get(n, 0)
        for n, c in count.items():
            freq[c].append(n)

        res = []
        for i in range(len(freq) - 1, 0, -1):
            for n in freq[i]:
                res.append(n)
                if len(res) == k:
                    return res
```

1. Count occurrences of each number in a hash map.
2. Build `freq`, where `freq[c]` is the list of numbers that appear exactly `c` times.
3. Walk the buckets from the highest count down, collecting numbers until we have `k`.

## Complexity

- **Time:** O(n) — counting is O(n), filling buckets is O(distinct), and the scan touches each bucket/number at most once.
- **Space:** O(n) — the count map plus `n + 1` buckets.

## Pattern to remember

> [!IMPORTANT]
> **Bucket sort by frequency.** When the values you'd sort by are bounded by `n`, index an array by that value. Compare: heap of size `k` gives O(n log k); sorting gives O(n log n).

## Edge cases

- `k` equals the number of distinct elements → returns all of them.
- Single element array → bucket `1` holds it.

## My notes

> [!WARNING]
> **What tripped me up:** _not written yet._

# 347. Top K Frequent Elements

**Link:** https://leetcode.com/problems/top-k-frequent-elements/
**Difficulty:** Medium
**Topic:** Hash Map, Bucket Sort

## Problem

Given an integer array `nums` and an integer `k`, return the `k` most frequent elements (any order).

## The Key Insight

A frequency can never be larger than `len(nums)`. That means frequencies fit in a fixed-size array of buckets indexed by count — so we can "sort by frequency" in linear time with **bucket sort** instead of a heap or a full sort.

## Approach (your solution)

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

## Pattern to Remember

**Bucket sort by frequency.** When the values you'd sort by are bounded by `n`, index an array by that value. Compare: heap of size `k` gives O(n log k); sorting gives O(n log n).

## Edge Cases Handled

- `k` equals the number of distinct elements → returns all of them.
- Single element array → bucket `1` holds it.

## What I Got Wrong / Things to Watch

_(fill in anything that tripped you up)_

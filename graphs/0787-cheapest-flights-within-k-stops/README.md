<!--
Title: Cheapest Flights Within K Stops
Difficulty: Medium
Topic: Graph, Bellman-Ford, Dynamic Programming
Link: https://leetcode.com/problems/cheapest-flights-within-k-stops/
-->

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
  <img alt="787. Cheapest Flights Within K Stops · Medium · O(k · E) time, O(n) space" src="assets/banner-light.svg" width="100%">
</picture>

<p align="center">
  <a href="https://leetcode.com/problems/cheapest-flights-within-k-stops/"><b>Open on LeetCode ↗</b></a> &nbsp;·&nbsp;
  <a href="solution.py"><b>solution.py</b></a> &nbsp;·&nbsp;
  <a href="../../README.md"><b>All problems</b></a>
</p>

## The problem

Given `n` cities and weighted directed `flights`, return the cheapest price from `src` to `dst` using **at most `k` stops**, or `-1`.

## The idea

> [!TIP]
> Round i finds the cheapest price using at most i + 1 flights. Relax every edge from a copy of last round's prices, k + 1 times.

At most `k` stops means at most `k + 1` edges. **Bellman-Ford** relaxes every edge once per round, and after round `i` the prices are optimal among paths of ≤ `i` edges — so just run exactly `k + 1` rounds. Plain Dijkstra doesn't respect the stop limit.

## See it work

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/walkthrough-dark.svg">
  <img alt="Step-by-step walkthrough of 787. Cheapest Flights Within K Stops" src="assets/walkthrough-light.svg" width="100%">
</picture>

## The code

```python
class Solution:
    def findCheapestPrice(self, n: int, flights: List[List[int]], src: int, dst: int, k: int) -> int:
        prices = [float("inf")] * n
        prices[src] = 0
        for i in range(k + 1):
            tmpPrices = prices.copy()
            for s, d, p in flights:
                if prices[s] == float("inf"):
                    continue
                if prices[s] + p < tmpPrices[d]:
                    tmpPrices[d] = prices[s] + p
            prices = tmpPrices
        return -1 if prices[dst] == float("inf") else prices[dst]
```

- `prices[src] = 0`, everything else `inf`.
- Repeat `k + 1` times: copy `prices` into `tmpPrices`, then relax every flight `s → d` using the **old** `prices[s]` and write into `tmpPrices[d]`.
- The copy is the key detail: it prevents chaining several edges within one round, which would silently use more stops than allowed.

## Complexity

- **Time:** O(k · E) — `k + 1` rounds over all `E` flights.
- **Space:** O(n).

## Pattern to remember

> [!IMPORTANT]
> **Bellman-Ford with a bounded number of edges** (copy the distance array each round). Also solvable with BFS by level or Dijkstra on `(cost, node, stops)` states.

## Edge cases

- Unreachable `dst` → stays `inf` → `-1`.
- `k = 0` → only direct flights count.
- Skipping `prices[s] == inf` avoids relaxing from unreached cities.
- Note: `import heapq` in the original submission was unused, so it's dropped here.

## My notes

> [!WARNING]
> **What tripped me up:** _not written yet._

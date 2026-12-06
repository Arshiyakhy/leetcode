# 787. Cheapest Flights Within K Stops

**Link:** https://leetcode.com/problems/cheapest-flights-within-k-stops/
**Difficulty:** Medium
**Topic:** Graph, Bellman-Ford, Dynamic Programming

## Problem

Given `n` cities and weighted directed `flights`, return the cheapest price from `src` to `dst` using **at most `k` stops**, or `-1`.

## The Key Insight

At most `k` stops means at most `k + 1` edges. **Bellman-Ford** relaxes every edge once per round, and after round `i` the prices are optimal among paths of ≤ `i` edges — so just run exactly `k + 1` rounds. Plain Dijkstra doesn't respect the stop limit.

## Approach (your solution)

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

## Pattern to Remember

**Bellman-Ford with a bounded number of edges** (copy the distance array each round). Also solvable with BFS by level or Dijkstra on `(cost, node, stops)` states.

## Edge Cases Handled

- Unreachable `dst` → stays `inf` → `-1`.
- `k = 0` → only direct flights count.
- Skipping `prices[s] == inf` avoids relaxing from unreached cities.
- Note: `import heapq` in the original submission was unused, so it's dropped here.

## What I Got Wrong / Things to Watch

_(fill in anything that tripped you up)_

<!--
Title: Alert Using Same Key-Card Three or More Times in a One Hour Period
Difficulty: Medium
Topic: Array, Hash Table, String, Sorting
Link: https://leetcode.com/problems/alert-using-same-key-card-three-or-more-times-in-a-one-hour-period/
Time: O(n log n)
Space: O(n)
Pattern: Group by person, sort, window of 3
-->

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
  <img alt="1604. Alert Using Same Key-Card Three or More Times in a One Hour Period · Medium · O(n log n) time, O(n) space" src="assets/banner-light.svg" width="100%">
</picture>

<p align="center">
  <a href="https://leetcode.com/problems/alert-using-same-key-card-three-or-more-times-in-a-one-hour-period/"><b>Open on LeetCode ↗</b></a> &nbsp;·&nbsp;
  <a href="solution.py"><b>solution.py</b></a> &nbsp;·&nbsp;
  <a href="../../README.md"><b>All problems</b></a>
</p>

## The problem

Given parallel lists of names and `"HH:MM"` times (one day), return, sorted, the names of everyone who used their card 3 or more times within any one-hour window.

| Input | Output |
| :-- | :-- |
| `keyName = ["daniel","daniel","daniel","luis","luis","luis","luis"]`, `keyTime = ["10:00","10:40","11:00","09:00","11:00","13:00","15:00"]` | `["daniel"]` |

## The idea

> [!TIP]
> Convert times to minutes, group them by person and sort. Three uses fit in an hour exactly when some times[i + 2] − times[i] ≤ 60.

After sorting one person's times, the tightest group of three consecutive uses is always three neighbours. So checking `lst[i + 2] - lst[i] <= 60` for every `i` finds any alert in one pass.

## The code

```python
class Solution:
    def alertNames(self, keyName: List[str], keyTime: List[str]) -> List[str]:
        times = defaultdict(list)
        result = []
        for i in range(len(keyName)):
            time = keyTime[i].split(":")
            minutes = int(time[0]) * 60 + int(time[1])
            times[keyName[i]].append(minutes)
        for person in times:
            lst = times[person]
            lst.sort()
            for i in range(len(lst) - 2):
                if lst[i + 2] - lst[i] <= 60:
                    result.append(person)
                    break
        return sorted(result)
```

- `"10:40"` → `10 * 60 + 40` minutes, so times compare as plain integers.
- `defaultdict(list)` groups minutes by name.
- `break` after the first hit so each name is added once, then `sorted(result)` gives alphabetical order.

## Complexity

- **Time:** O(n log n)
- **Space:** O(n)

## Pattern to remember

> [!IMPORTANT]
> **Sort, then compare elements k − 1 apart.** "k events within a window" on sorted data only needs `a[i + k - 1] - a[i]`.

## Edge cases

- Exactly 60 minutes apart counts (`<= 60`).
- Fewer than three uses → the inner loop never runs.

## My notes

> [!WARNING]
> **What tripped me up:** _not written yet._

<!--
Title: Two Sum
Difficulty: Easy
Topic: Array, Hash Map
Link: https://leetcode.com/problems/two-sum/
-->
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
  <img alt="1. Two Sum · Easy · Array, Hash Map · O(n) time, O(n) space" src="assets/banner-light.svg" width="100%">
</picture>

<p align="center">
  <a href="https://leetcode.com/problems/two-sum/"><b>Open on LeetCode ↗</b></a> &nbsp;·&nbsp;
  <a href="solution.py"><b>solution.py</b></a> &nbsp;·&nbsp;
  <a href="solution.cpp"><b>solution.cpp</b></a> &nbsp;·&nbsp;
  <a href="../../README.md"><b>All problems</b></a>
</p>

## The problem

Given an array of integers `nums` and an integer `target`, return the **indices** of the two numbers that add up to `target`. There is exactly one answer, and you can't use the same element twice.

| Input | Output | Why |
| :-- | :-- | :-- |
| `nums = [2, 7, 11, 15]`, `target = 9` | `[0, 1]` | `2 + 7 = 9` |
| `nums = [3, 2, 4]`, `target = 6` | `[1, 2]` | `2 + 4 = 6` (not `3 + 3`) |

## The idea

> [!TIP]
> At every number, ask one question: **"Have I already seen the number that completes the pair?"**
> That partner is `target - num`. A hash map of `{number: index}` answers "have I seen it?" in **O(1)** instead of re-scanning the array.

Brute force checks every pair, which is **O(n²)**. The hash map trades a little memory for a single pass.

## See it work

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/walkthrough-dark.svg">
  <img alt="Step-by-step: scanning [3, 2, 4] with a seen map until 4 finds its partner 2 at index 1" src="assets/walkthrough-light.svg" width="100%">
</picture>

## The algorithm

1. Make an empty map `seen` of `number → index`.
2. Walk the array with `i` and `num`.
3. Compute the partner: `remaining = target - num`.
4. **Check first:** if `remaining` is in `seen`, return `[seen[remaining], i]`.
5. **Then store:** `seen[num] = i`, and move on.

## The code

```python
class Solution:
    def twoSum(self, nums, target):
        seen = {}                          # number -> index
        for i, num in enumerate(nums):
            remaining = target - num       # the partner we need
            if remaining in seen:          # check BEFORE storing
                return [seen[remaining], i]
            seen[num] = i
```

## Also in C++

```cpp
class Solution {
public:
    vector<int> twoSum(vector<int>& nums, int target) {
        unordered_map<int, int> seen;   // number -> its index
        for (int i = 0; i < nums.size(); i++) {
            int need = target - nums[i];
            if (seen.count(need)) {
                return {seen[need], i};
            }
            seen[nums[i]] = i;
        }
        return {};
    }
};
```

- Same one-pass idea: `unordered_map` plays the dict, mapping each number to its index.
- `seen.count(need)` is the C++ way of asking `need in seen`.

Accepted on LeetCode in 2 ms.

## Complexity

| Approach | Time | Space | Note |
| :-- | :--: | :--: | :-- |
| Brute force, every pair | O(n²) | O(1) | 100 million checks for n = 10,000 |
| **Hash map, one pass** | **O(n)** | **O(n)** | each lookup and insert is O(1) on average |

<details>
<summary><b>Brute force version</b></summary>

```python
for i in range(len(nums)):
    for j in range(i + 1, len(nums)):
        if nums[i] + nums[j] == target:
            return [i, j]
```

For every element it scans the rest of the array for the partner. Correct, but it re-asks "does X exist?" with a full scan each time.

</details>

<details>
<summary><b>Trace table for <code>[2, 7, 11, 15]</code>, target 9</b></summary>

| i | num | remaining | in seen? | seen after |
| :-: | :-: | :-: | :-- | :-- |
| 0 | 2 | 7 | No | `{2: 0}` |
| 1 | 7 | 2 | **Yes** → return `[0, 1]` | — |

It never reaches index 2 or 3: it stops the moment the pair is found.

</details>

## Pattern to remember

> [!IMPORTANT]
> **"Have I seen X before?" → hash map, not nested loops.**
> Whenever brute force re-scans an array to answer "does this exist?", a hash map usually turns O(n²) into O(n).

Same pattern in:

- **Contains Duplicate**: seen numbers → boolean
- **Longest Consecutive Sequence**: seen numbers, used to skip re-counting streaks
- **Group Anagrams**: seen sorted-string signature → list of words

## Edge cases

- **Duplicates that sum to target** (`[3, 3]`, target 6): works because of check-before-insert. The second 3 finds the first one at a different index.
- **Negative numbers and zero**: dict keys don't care about sign.
- **No answer**: the problem guarantees one. In real code, return `None` or raise after the loop.

## My notes

> [!WARNING]
> **What tripped me up:** _not written yet._ Did you first insert before checking and hit the `[0, 0]` bug? Forget `enumerate` and track `i` by hand? Write it here; this is the most useful section when reviewing.

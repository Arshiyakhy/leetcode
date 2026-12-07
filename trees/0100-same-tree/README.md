<!--
Title: Same Tree
Difficulty: Easy
Topic: Binary Tree, DFS
Link: https://leetcode.com/problems/same-tree/
-->

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
  <img alt="100. Same Tree · Easy · O(n) time, O(h) space" src="assets/banner-light.svg" width="100%">
</picture>

<p align="center">
  <a href="https://leetcode.com/problems/same-tree/"><b>Open on LeetCode ↗</b></a> &nbsp;·&nbsp;
  <a href="solution.py"><b>solution.py</b></a> &nbsp;·&nbsp;
  <a href="solution.c"><b>solution.c</b></a> &nbsp;·&nbsp;
  <a href="../../README.md"><b>All problems</b></a>
</p>

## The problem

Given roots `p` and `q`, return whether the two binary trees are structurally identical with the same values.

## The idea

> [!TIP]
> Two trees are the same if the roots match and the left subtrees are the same and the right subtrees are the same.

Two trees are the same if their roots match **and** their left subtrees are the same **and** their right subtrees are the same — a direct recursive definition.

## See it work

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/walkthrough-dark.svg">
  <img alt="Step-by-step walkthrough of 100. Same Tree" src="assets/walkthrough-light.svg" width="100%">
</picture>

## The code

```python
class Solution(object):
    def isSameTree(self, p, q):
        """
        :type p: Optional[TreeNode]
        :type q: Optional[TreeNode]
        :rtype: bool
        """
        if p is None and q is None:
            return True
        if p is None or q is None:
            return False
        if p.val == q.val:
            return self.isSameTree(p.left, q.left) and self.isSameTree(p.right, q.right)
        return False
```

- Both `None` → same (base case).
- Exactly one `None` → different shape.
- Values equal → recurse on both children pairs; otherwise `False`.

## Also in C

```c
/**
 * Definition for a binary tree node.
 * struct TreeNode {
 *     int val;
 *     struct TreeNode *left;
 *     struct TreeNode *right;
 * };
 */
bool isSameTree(struct TreeNode* p, struct TreeNode* q) {
    if (p == NULL && q == NULL) return true;
    if (p == NULL || q == NULL) return false;
    if (p->val != q->val) return false;
    return isSameTree(p->left, q->left) &&
           isSameTree(p->right, q->right);
}
```

- Same recursion: both empty → equal; one empty or values differ → not equal; otherwise compare both subtrees.

Accepted on LeetCode in 0 ms.

## Complexity

- **Time:** O(n) — each node pair is visited at most once.
- **Space:** O(h) — recursion depth equals tree height.

## Pattern to remember

> [!IMPORTANT]
> **Simultaneous DFS over two trees.** Reused in Subtree of Another Tree and Symmetric Tree.

## Edge cases

- Both empty → `True`.
- Same values, different structure (`[1,2]` vs `[1,null,2]`) → caught by the one-`None` check.

## My notes

> [!WARNING]
> **What tripped me up:** _not written yet._

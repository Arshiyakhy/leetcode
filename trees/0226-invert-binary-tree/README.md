<!--
Title: Invert Binary Tree
Difficulty: Easy
Topic: Tree, DFS, BFS, Binary Tree
Link: https://leetcode.com/problems/invert-binary-tree/
Time: O(n)
Space: O(h)
Pattern: Swap children, recurse
-->

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
  <img alt="226. Invert Binary Tree · Easy · O(n) time, O(h) space" src="assets/banner-light.svg" width="100%">
</picture>

<p align="center">
  <a href="https://leetcode.com/problems/invert-binary-tree/"><b>Open on LeetCode ↗</b></a> &nbsp;·&nbsp;
  <a href="solution.c"><b>solution.c</b></a> &nbsp;·&nbsp;
  <a href="../../README.md"><b>All problems</b></a>
</p>

## The problem

Mirror a binary tree: swap the left and right children of every node. Return the root.

| Input | Output |
| :-- | :-- |
| `root = [4,2,7,1,3,6,9]` | `[4,7,2,9,6,3,1]` |

## The idea

> [!TIP]
> Inverting a tree means swapping the two children of the root and inverting each subtree, the same task one level down.

Every node needs exactly one swap, and the order doesn't matter: you can swap before or after recursing. Recursion visits each node once.

## The code

```c
/**
 * Definition for a binary tree node.
 * struct TreeNode {
 *     int val;
 *     struct TreeNode *left;
 *     struct TreeNode *right;
 * };
 */
struct TreeNode* invertTree(struct TreeNode* root) {
    if(root==NULL)
        return NULL;
    if(root->right==NULL && root-> left == NULL)
        return root;
    struct TreeNode *middle;
    middle = root->left;
    root->left = root->right;
    root->right=middle;
    invertTree(root->left);
    invertTree(root->right);
    return root;
}
```

- `middle` is the temporary used for the swap.
- The leaf check is an early exit; the `NULL` base case alone would also handle it.
- BFS version: use a queue and swap the children of every node you pop.

## Complexity

- **Time:** O(n)
- **Space:** O(h)

## Pattern to remember

> [!IMPORTANT]
> **Apply the same operation at every node** with a pre-order DFS.

## Edge cases

- Empty tree → `NULL`.
- One node → unchanged.

## My notes

> [!WARNING]
> **What tripped me up:** _not written yet._

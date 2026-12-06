<!--
Title: Symmetric Tree
Difficulty: Easy
Topic: Tree, DFS, BFS, Binary Tree
Link: https://leetcode.com/problems/symmetric-tree/
Time: O(n)
Space: O(h)
Pattern: Mirror-compare two subtrees
-->

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
  <img alt="101. Symmetric Tree · Easy · O(n) time, O(h) space" src="assets/banner-light.svg" width="100%">
</picture>

<p align="center">
  <a href="https://leetcode.com/problems/symmetric-tree/"><b>Open on LeetCode ↗</b></a> &nbsp;·&nbsp;
  <a href="solution.c"><b>solution.c</b></a> &nbsp;·&nbsp;
  <a href="../../README.md"><b>All problems</b></a>
</p>

## The problem

Return whether a binary tree is a mirror image of itself around its centre.

| Input | Output |
| :-- | :-- |
| `root = [1,2,2,3,4,4,3]` | `true` |
| `root = [1,2,2,null,3,null,3]` | `false` |

## The idea

> [!TIP]
> Compare the left and right subtrees as mirrors: values match, left's left mirrors right's right, and left's right mirrors right's left.

It's Same Tree with the children crossed. Two subtrees are mirrors when their roots match and their outer and inner pairs are mirrors too.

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
bool isMirror(struct TreeNode *left,struct TreeNode *right){
    if(!left && !right)
        return TRUE;
    if(!left || !right)
        return FALSE;
    return(left->val==right->val && isMirror(left->right, right->left) && isMirror(left->left,right->right));
}
bool isSymmetric(struct TreeNode* root) {
    if(!root)
        return TRUE;
    return isMirror(root->left,root->right);

}
```

- `isMirror(left->right, right->left)` checks the inner pair; `isMirror(left->left, right->right)` checks the outer pair.
- Both `NULL` → `true`; exactly one `NULL` → `false`.

## Complexity

- **Time:** O(n)
- **Space:** O(h)

## Pattern to remember

> [!IMPORTANT]
> **Two-pointer DFS over a tree**, like Same Tree but with crossed children.

## Edge cases

- Empty tree → symmetric.
- One node → symmetric.

## My notes

> [!WARNING]
> **What tripped me up:** _not written yet._

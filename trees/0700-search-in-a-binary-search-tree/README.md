<!--
Title: Search in a Binary Search Tree
Difficulty: Easy
Topic: Tree, Binary Search Tree, Binary Tree
Link: https://leetcode.com/problems/search-in-a-binary-search-tree/
Time: O(h)
Space: O(h)
Pattern: Go left or right by comparing
-->

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
  <img alt="700. Search in a Binary Search Tree · Easy · O(h) time, O(h) space" src="assets/banner-light.svg" width="100%">
</picture>

<p align="center">
  <a href="https://leetcode.com/problems/search-in-a-binary-search-tree/"><b>Open on LeetCode ↗</b></a> &nbsp;·&nbsp;
  <a href="solution.c"><b>solution.c</b></a> &nbsp;·&nbsp;
  <a href="../../README.md"><b>All problems</b></a>
</p>

## The problem

Find the node in a BST whose value is `val` and return its subtree, or `NULL`.

| Input | Output |
| :-- | :-- |
| `root = [4,2,7,1,3]`, `val = 2` | `[2,1,3]` |
| `val = 5` | `[]` |

## The idea

> [!TIP]
> BST order tells you which side to search: smaller values are left, larger are right. Only one path is ever followed.

At each node, one comparison rules out an entire subtree, so you walk a single root-to-leaf path at most.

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
struct TreeNode* searchBST(struct TreeNode* root, int val) {
    if(root==NULL)
        return NULL;
    if(root->val>val)
        return searchBST(root->left,val);
    else if(root->val<val)
        return searchBST(root->right,val);
    else
        return root;
    return NULL;
}
```

- `root->val > val` → search left; `<` → search right; equal → found.
- The trailing `return NULL;` is unreachable but harmless.
- Iterative version: `while (root && root->val != val) root = val < root->val ? root->left : root->right;` uses O(1) space.

## Complexity

- **Time:** O(h)
- **Space:** O(h)

## Pattern to remember

> [!IMPORTANT]
> **BST property → binary search on a tree.** Time is the height: O(log n) if balanced, O(n) if skewed.

## Edge cases

- Empty tree or value missing → `NULL`.

## My notes

> [!WARNING]
> **What tripped me up:** _not written yet._

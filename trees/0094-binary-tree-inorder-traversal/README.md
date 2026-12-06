<!--
Title: Binary Tree Inorder Traversal
Difficulty: Easy
Topic: Stack, Tree, DFS, Binary Tree
Link: https://leetcode.com/problems/binary-tree-inorder-traversal/
Time: O(n)
Space: O(n)
Pattern: Left, node, right
-->

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
  <img alt="94. Binary Tree Inorder Traversal · Easy · O(n) time, O(n) space" src="assets/banner-light.svg" width="100%">
</picture>

<p align="center">
  <a href="https://leetcode.com/problems/binary-tree-inorder-traversal/"><b>Open on LeetCode ↗</b></a> &nbsp;·&nbsp;
  <a href="solution.c"><b>solution.c</b></a> &nbsp;·&nbsp;
  <a href="../../README.md"><b>All problems</b></a>
</p>

## The problem

Return the inorder traversal (left subtree, node, right subtree) of a binary tree's values.

| Input | Output |
| :-- | :-- |
| `root = [1,null,2,3]` | `[1,3,2]` |

## The idea

> [!TIP]
> Recurse left, record the node, recurse right. In a BST this lists the values in sorted order.

The helper writes into a shared array through `idx`, so every recursive call appends in the correct position without returning arrays.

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
/**
 * Note: The returned array must be malloced, assume caller calls free().
 */
void inorder(struct TreeNode* root, int* arr, int* idx) {
    if (root == NULL) return;
    inorder(root->left, arr, idx);
    arr[(*idx)++] = root->val;
    inorder(root->right, arr, idx);
}

int* inorderTraversal(struct TreeNode* root, int* returnSize) {
    // A binary tree with n nodes has at most n elements
    // LeetCode constraints say up to 100 nodes
    int* result = malloc(100 * sizeof(int));
    *returnSize = 0;
    inorder(root, result, returnSize);
    return result;
}
```

- `arr[(*idx)++] = root->val` writes, then advances the shared index.
- `*returnSize` doubles as that index, so it holds the count at the end.
- The array is sized for LeetCode's 100-node limit.
- Iterative version: push left children onto a stack, pop, record, then move to the right child.

## Complexity

- **Time:** O(n)
- **Space:** O(n)

## Pattern to remember

> [!IMPORTANT]
> **Inorder = sorted order for a BST.** It's the base of Kth Smallest and Validate BST.

## Edge cases

- Empty tree → `*returnSize = 0`.

## My notes

> [!WARNING]
> **What tripped me up:** _not written yet._

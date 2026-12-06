<!--
Title: Delete Node in a BST
Difficulty: Medium
Topic: Tree, Binary Search Tree, Binary Tree
Link: https://leetcode.com/problems/delete-node-in-a-bst/
Time: O(h)
Space: O(h)
Pattern: Replace with the in-order successor
-->

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
  <img alt="450. Delete Node in a BST · Medium · O(h) time, O(h) space" src="assets/banner-light.svg" width="100%">
</picture>

<p align="center">
  <a href="https://leetcode.com/problems/delete-node-in-a-bst/"><b>Open on LeetCode ↗</b></a> &nbsp;·&nbsp;
  <a href="solution.c"><b>solution.c</b></a> &nbsp;·&nbsp;
  <a href="../../README.md"><b>All problems</b></a>
</p>

## The problem

Delete the node with value `key` from a BST and return the (possibly new) root, keeping it a valid BST.

| Input | Output |
| :-- | :-- |
| `root = [5,3,6,2,4,null,7]`, `key = 3` | `[5,4,6,2,null,null,7]` |

## The idea

> [!TIP]
> 0 or 1 child: replace the node with its child. 2 children: copy in the smallest value from the right subtree, then delete that value from the right subtree.

The in-order successor (leftmost node of the right subtree) is larger than everything on the left and smaller than everything else on the right, so it can take the deleted node's place without breaking BST order. It has no left child, so removing it falls into the easy case.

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
struct TreeNode* deleteNode(struct TreeNode* root, int key) {
    if(root==NULL)
        return NULL;
    if(root->val>key)
        root->left = deleteNode(root->left,key);
    else if(root->val<key)
        root->right = deleteNode(root->right,key);
    else{
        if(root->right==NULL && root->left==NULL){
            free(root);
            return NULL;}
        else if(root->right==NULL){
            struct TreeNode *temp=root->left;
            free(root);
            return temp;
        }
        else if(root->left==NULL){
            struct TreeNode *temp=root->right;
            free(root);
            return temp;
        }
        else{
            struct TreeNode *s=root->right;
            while(s->left !=NULL)
                s=s->left;
            root->val=s->val;
            root->right = deleteNode(root->right, s->val);    
        }
    }
    return root;
}
```

- Recursing with `root->left = deleteNode(root->left, key)` lets each call return the new subtree root, so re-linking is automatic.
- Leaf → free and return `NULL`.
- One child → free the node and return that child.
- Two children → `s` walks left from `root->right`; copy `s->val`, then delete it from the right subtree.

## Complexity

- **Time:** O(h)
- **Space:** O(h)

## Pattern to remember

> [!IMPORTANT]
> **BST deletion's three cases.** Return the new subtree root from each recursive call so the parent re-links itself.

## Edge cases

- Key not in the tree → the tree comes back unchanged.
- Deleting the root → a new root is returned.

## My notes

> [!WARNING]
> **What tripped me up:** _not written yet._

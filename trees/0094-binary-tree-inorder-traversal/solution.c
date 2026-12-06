/*
 * 94. Binary Tree Inorder Traversal
 * https://leetcode.com/problems/binary-tree-inorder-traversal/
 * Submitted in C on LeetCode.
 */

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

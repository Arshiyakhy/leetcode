/*
 * 226. Invert Binary Tree
 * https://leetcode.com/problems/invert-binary-tree/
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

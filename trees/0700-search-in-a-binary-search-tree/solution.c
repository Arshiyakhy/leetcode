/*
 * 700. Search in a Binary Search Tree
 * https://leetcode.com/problems/search-in-a-binary-search-tree/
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

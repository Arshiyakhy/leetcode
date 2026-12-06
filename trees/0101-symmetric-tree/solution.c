/*
 * 101. Symmetric Tree
 * https://leetcode.com/problems/symmetric-tree/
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

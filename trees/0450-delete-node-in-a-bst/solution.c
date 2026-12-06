/*
 * 450. Delete Node in a BST
 * https://leetcode.com/problems/delete-node-in-a-bst/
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

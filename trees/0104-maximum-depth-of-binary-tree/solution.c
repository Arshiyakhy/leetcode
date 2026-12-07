/**
 * Definition for a binary tree node.
 * struct TreeNode {
 *     int val;
 *     struct TreeNode *left;
 *     struct TreeNode *right;
 * };
 */
int maxDepth(struct TreeNode* root) {
    if(root==NULL)
        return 0;
    struct TreeNode** queue = malloc(10000 * sizeof(struct TreeNode*));
    int front = 0, back = 0, depth = 0;
    queue[back++] = root;
    while(front<back){
        int levelSize = back - front;   // number of nodes at current level
        depth++;
        for (int i = 0; i < levelSize; i++) {
            struct TreeNode* node = queue[front++];
            if (node->left)  queue[back++] = node->left;
            if (node->right) queue[back++] = node->right;
        }
    }

    free(queue);
    return depth;
}

/*
 * 876. Middle of the Linked List
 * https://leetcode.com/problems/middle-of-the-linked-list/
 * Submitted in C on LeetCode.
 */

/**
 * Definition for singly-linked list.
 * struct ListNode {
 *     int val;
 *     struct ListNode *next;
 * };
 */
struct ListNode* middleNode(struct ListNode* head) {
    if(head==NULL)
        return NULL;
    struct ListNode* fast = head;
    struct ListNode* slow = head;
    while(fast != NULL && fast->next !=NULL){
        fast = fast->next->next;
        slow = slow->next;
    }
    return slow;
    
}

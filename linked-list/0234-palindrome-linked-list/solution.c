/*
 * 234. Palindrome Linked List
 * https://leetcode.com/problems/palindrome-linked-list/
 * Submitted in C on LeetCode.
 */

/**
 * Definition for singly-linked list.
 * struct ListNode {
 *     int val;
 *     struct ListNode *next;
 * };
 */
struct ListNode* reverse(struct ListNode* head){
    if(head==NULL)
        return NULL;
    struct ListNode *p=NULL;
    struct ListNode *c=head;
    struct ListNode *n=NULL;
    while(c!=NULL){
        n=c->next;
        c->next=p;
        p=c;
        c = n;
    }
    return p;
}
bool isPalindrome(struct ListNode* head) {
    struct ListNode *fast = head;
    struct ListNode *slow = head;
    struct ListNode *middle = head;
    while(fast!=NULL && fast->next !=NULL){
        fast = fast->next->next;
        slow = slow->next;
        middle = middle->next;
    }
    slow = reverse(slow);
    while(head!=middle){
        if(slow->val != head->val)
            return FALSE;
        head = head->next;
        slow = slow->next;
    }
    return TRUE;
}

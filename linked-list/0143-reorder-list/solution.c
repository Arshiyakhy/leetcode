/**
 * Definition for singly-linked list.
 * struct ListNode {
 *     int val;
 *     struct ListNode *next;
 * };
 */
void reorderList(struct ListNode* head) {
    if(head==NULL || head->next==NULL || head->next->next==NULL)
        return;
    struct ListNode *end=head;
    struct ListNode *befend=head;
    while(end->next != NULL)
        end=end->next;
    while(befend->next!= end)
        befend = befend ->next;
    struct ListNode *save=head->next;
    end->next=head->next;
    head->next=end;
    befend->next=NULL;
    reorderList(save);
}

/*
 * 328. Odd Even Linked List
 * https://leetcode.com/problems/odd-even-linked-list/
 * Submitted in C on LeetCode.
 */

struct ListNode* oddEvenList(struct ListNode* head) {
    struct ListNode oddDummy = {0, NULL};
    struct ListNode evenDummy = {0, NULL};
    struct ListNode *odd = &oddDummy;
    struct ListNode *even = &evenDummy;
    int index = 1;

    while (head != NULL) {
        if (index % 2 != 0) {
            odd->next = head;
            odd = odd->next;
        } else {
            even->next = head;
            even = even->next;
        }
        head = head->next;
        index++;
    }

    even->next = NULL;
    odd->next = evenDummy.next;
    return oddDummy.next;
}

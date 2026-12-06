"""
83. Remove Duplicates from Sorted List
https://leetcode.com/problems/remove-duplicates-from-sorted-list/
"""


class ListNode(object):
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


def build_list(values):
    dummy = tail = ListNode()
    for v in values:
        tail.next = ListNode(v)
        tail = tail.next
    return dummy.next


def to_list(head):
    out = []
    while head:
        out.append(head.val)
        head = head.next
    return out


class Solution(object):
    def deleteDuplicates(self, head):
        """
        :type head: Optional[ListNode]
        :rtype: Optional[ListNode]
        """
        current = head

        while current and current.next:
            if current.val == current.next.val:
                current.next = current.next.next
            else:
                current = current.next

        return head



if __name__ == "__main__":
    sol = Solution()

    print(to_list(sol.deleteDuplicates(build_list([1, 1, 2]))))        # [1, 2]
    print(to_list(sol.deleteDuplicates(build_list([1, 1, 2, 3, 3]))))  # [1, 2, 3]
    print(to_list(sol.deleteDuplicates(build_list([]))))               # []

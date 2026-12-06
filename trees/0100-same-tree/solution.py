"""
100. Same Tree
https://leetcode.com/problems/same-tree/
"""

from collections import deque


class TreeNode(object):
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


def build_tree(values):
    """Helper: build a tree from a LeetCode-style level-order list."""
    if not values or values[0] is None:
        return None
    root = TreeNode(values[0])
    q = deque([root])
    i = 1
    while q and i < len(values):
        node = q.popleft()
        if i < len(values) and values[i] is not None:
            node.left = TreeNode(values[i])
            q.append(node.left)
        i += 1
        if i < len(values) and values[i] is not None:
            node.right = TreeNode(values[i])
            q.append(node.right)
        i += 1
    return root


class Solution(object):
    def isSameTree(self, p, q):
        """
        :type p: Optional[TreeNode]
        :type q: Optional[TreeNode]
        :rtype: bool
        """
        if p is None and q is None:
            return True
        if p is None or q is None:
            return False
        if p.val == q.val:
            return self.isSameTree(p.left, q.left) and self.isSameTree(p.right, q.right)
        return False



if __name__ == "__main__":
    sol = Solution()

    print(sol.isSameTree(build_tree([1, 2, 3]), build_tree([1, 2, 3])))        # True
    print(sol.isSameTree(build_tree([1, 2]), build_tree([1, None, 2])))        # False
    print(sol.isSameTree(build_tree([1, 2, 1]), build_tree([1, 1, 2])))        # False

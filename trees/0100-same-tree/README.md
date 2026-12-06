# 100. Same Tree

**Link:** https://leetcode.com/problems/same-tree/
**Difficulty:** Easy
**Topic:** Binary Tree, DFS

## Problem

Given roots `p` and `q`, return whether the two binary trees are structurally identical with the same values.

## The Key Insight

Two trees are the same if their roots match **and** their left subtrees are the same **and** their right subtrees are the same — a direct recursive definition.

## Approach (your solution)

```python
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
```

- Both `None` → same (base case).
- Exactly one `None` → different shape.
- Values equal → recurse on both children pairs; otherwise `False`.

## Complexity

- **Time:** O(n) — each node pair is visited at most once.
- **Space:** O(h) — recursion depth equals tree height.

## Pattern to Remember

**Simultaneous DFS over two trees.** Reused in Subtree of Another Tree and Symmetric Tree.

## Edge Cases Handled

- Both empty → `True`.
- Same values, different structure (`[1,2]` vs `[1,null,2]`) → caught by the one-`None` check.

## What I Got Wrong / Things to Watch

_(fill in anything that tripped you up)_

<!--
Title: Construct Binary Tree from Preorder and Inorder Traversal
Difficulty: Medium
Topic: Binary Tree, Divide and Conquer, Recursion, Hash Map
Link: https://leetcode.com/problems/construct-binary-tree-from-preorder-and-inorder-traversal/
-->
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
  <img alt="105. Construct Binary Tree from Preorder and Inorder Traversal · Medium · O(n) time, O(n) space" src="assets/banner-light.svg" width="100%">
</picture>

<p align="center">
  <a href="https://leetcode.com/problems/construct-binary-tree-from-preorder-and-inorder-traversal/"><b>Open on LeetCode ↗</b></a> &nbsp;·&nbsp;
  <a href="solution.py"><b>solution.py</b></a> &nbsp;·&nbsp;
  <a href="../../README.md"><b>All problems</b></a>
</p>

## The problem

Given `preorder` and `inorder` traversals of the **same** binary tree (all values unique), rebuild the tree and return its root.

| Input | Output |
| :-- | :-- |
| `preorder = [3, 9, 20, 15, 7]`<br>`inorder = [9, 3, 15, 20, 7]` | `[3, 9, 20, null, null, 15, 7]` |

## The idea

> [!TIP]
> **Preorder tells you _what_ to build next. Inorder tells you _how to split_ the rest.**
> - Preorder visits the root first, so `preorder[0]` is always the root of the current subtree.
> - Inorder visits left, root, right, so everything left of the root in `inorder` is the left subtree, and everything right of it is the right subtree.
>
> Build the root, then recurse on the left and right slices. That is divide and conquer.

## See it work

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/walkthrough-dark.svg">
  <img alt="Step-by-step: the root from preorder splits inorder into a blue left part and a green right part, recursively building the tree" src="assets/walkthrough-light.svg" width="100%">
</picture>

Blue cells belong to the left subtree and green cells to the right. In both arrays the left chunk has the **same size** (`mid` values), which is why the preorder slice `[1 : mid + 1]` lines up with the inorder slice `[: mid]`.

## The algorithm

1. If the arrays are empty, return `None`.
2. `root = preorder[0]`.
3. Find the root in `inorder` at index `mid`. Then `mid` values go left and the rest go right.
4. Left subtree: `preorder[1 : mid + 1]` with `inorder[: mid]`.
5. Right subtree: `preorder[mid + 1 :]` with `inorder[mid + 1 :]`.

## The code

My first version is correct and short, but it is **O(n²)**:

```python
def buildTree(self, preorder, inorder):
    if not preorder or not inorder:
        return None
    root = TreeNode(preorder[0])
    mid = inorder.index(preorder[0])                                   # O(n) scan
    root.left = self.buildTree(preorder[1:mid + 1], inorder[:mid])     # O(n) copies
    root.right = self.buildTree(preorder[mid + 1:], inorder[mid + 1:])
    return root
```

> [!CAUTION]
> **Two lines look free but cost O(n) each, once per node:**
> `inorder.index(...)` is a linear scan, and every slice copies part of the list into a new one. Inside a recursion that runs n times, that is **O(n²)** time and space.

The optimal version fixes both: a hash map for O(1) lookups, and index bounds instead of slices.

```python
def buildTree(self, preorder, inorder):
    inorder_index = {val: i for i, val in enumerate(inorder)}   # value -> position, O(1) lookup
    self.pre_idx = 0                                             # next unused value in preorder

    def helper(in_left, in_right):
        if in_left > in_right:
            return None
        root_val = preorder[self.pre_idx]
        self.pre_idx += 1
        root = TreeNode(root_val)
        mid = inorder_index[root_val]
        root.left = helper(in_left, mid - 1)    # build left first: preorder order
        root.right = helper(mid + 1, in_right)
        return root

    return helper(0, len(inorder) - 1)
```

- `self.pre_idx` only moves forward. Preorder is root, then all of left, then all of right, and the recursion builds in that same order, so the counter always points at the next root.
- `helper(in_left, in_right)` describes a subtree with two integers into the original `inorder`. Nothing is copied.

## Complexity

| Approach | Time | Space | Note |
| :-- | :--: | :--: | :-- |
| Slicing + `.index()` (first version) | O(n²) | O(n²) | worst case on a skewed tree |
| **Hash map + index bounds** | **O(n)** | **O(n)** | map is O(n), recursion stack is O(h) |

<details>
<summary><b>Full trace with slices</b></summary>

- **Root:** `preorder[0] = 3`, found at inorder index 1. So `mid = 1`: 1 node left, 3 right.
- **Left:** `preorder[1:2] = [9]`, `inorder[:1] = [9]` → leaf `9`.
- **Right:** `preorder[2:] = [20, 15, 7]`, `inorder[2:] = [15, 20, 7]`
  - Root `20`, found at index 1 of `[15, 20, 7]`.
  - Left: `[15]` / `[15]` → leaf `15`.
  - Right: `[7]` / `[7]` → leaf `7`.

```
        3
      /   \
     9     20
          /  \
         15   7
```

</details>

## Pattern to remember

> [!IMPORTANT]
> **Rebuilding a tree from two traversals: one tells you the root, the other tells you the split.**
> And more broadly: a clean recursive solution can hide O(n) work in `.index()` or slicing. When recursing over an array, pass index bounds instead of copying sub-arrays.

Related:

- **Construct Binary Tree from Inorder and Postorder Traversal**: same idea, but the root comes from the *end* of postorder
- **Serialize and Deserialize Binary Tree**: one traversal plus explicit null markers instead of two traversals

## Edge cases

- **Single node** (`[-1]`, `[-1]`): `mid = 0`, both recursive calls get empty ranges, and one node is returned.
- **Empty input**: `if not preorder` (first version) or `in_left > in_right` (optimal) returns `None`.
- **Skewed tree** (every node only has a left child): this is where the O(n²) version is slowest.

## My notes

> [!WARNING]
> **What tripped me up:** _not written yet._ Did you notice that `.index()` and slicing are both O(n)? Good habit: whenever you recurse over an array, ask whether you're passing bounds or copying.

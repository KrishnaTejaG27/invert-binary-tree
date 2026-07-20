# Invert Binary Tree

Solution for the Blind 75 **Invert Binary Tree** problem.

## Problem

Given the root of a binary tree, invert the tree by swapping the left and right child of every node.

---

## Example

Original Tree

```text
        4
      /   \
     2     7
    / \   / \
   1   3 6   9
```

Inverted Tree

```text
        4
      /   \
     7     2
    / \   / \
   9   6 3   1
```

---

## Approach

This solution uses **Depth-First Search (DFS)** with recursion.

For every node:

1. Swap the left and right children.
2. Recursively invert the left subtree.
3. Recursively invert the right subtree.

Every node is visited exactly once.

---

## Complexity Analysis

**Time Complexity:** `O(n)`

**Space Complexity:** `O(n)`

where `h` is the height of the tree.

---

## Files

```text
solution.py       -> Recursive DFS solution
test_solution.py  -> Test cases
README.md         -> Problem explanation
```

---

## How to Run

```
python3 solution.py
```

Run tests:

```
python3 test_solution.py
```

---

## Status

✅ Completed

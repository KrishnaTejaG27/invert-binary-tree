"""
Problem:
Invert Binary Tree

Difficulty:
Easy

Approach:
Use recursion (Depth-First Search).

For every node:
1. Swap left and right children.
2. Recursively invert left subtree.
3. Recursively invert right subtree.

Time Complexity:
O(n)

Space Complexity:
O(h)
"""


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def invertTree(self, root):

        if root is None:
            return None

        root.left, root.right = root.right, root.left

        self.invertTree(root.left)
        self.invertTree(root.right)

        return root


def level_order(root):
    if not root:
        return []

    queue = [root]
    result = []

    while queue:
        node = queue.pop(0)

        if node:
            result.append(node.val)
            queue.append(node.left)
            queue.append(node.right)

    return result


if __name__ == "__main__":

    root = TreeNode(
        4,
        TreeNode(2, TreeNode(1), TreeNode(3)),
        TreeNode(7, TreeNode(6), TreeNode(9))
    )

    solution = Solution()

    inverted = solution.invertTree(root)

    print(level_order(inverted))
